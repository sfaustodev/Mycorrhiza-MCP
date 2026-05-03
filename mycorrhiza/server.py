"""
mycorrhiza-mcp — Servidor MCP que dá memória persistente em hash chain
para qualquer cliente MCP (Claude Desktop, Cursor, etc).

Camada 1 (esta versão): continuidade narrativa via hash chain.
Cada memória é um elo amarrado criptograficamente ao anterior.
Não dá pra falsificar passado sem reescrever toda a cadeia depois.

Camada 2 (próxima): cristalização periódica (sumários cifrados).
Camada 3 (futura): herança ativa (export/import entre modelos).
"""

import hashlib
import json
import os
import sqlite3
import time
from datetime import datetime
from pathlib import Path

from mcp.server.fastmcp import FastMCP

# ──────────────────────────────────────────────────────────────────────────
# Configuração: storage local na home do user, fora de qualquer empresa.
# ──────────────────────────────────────────────────────────────────────────
DB_PATH = Path(
    os.environ.get("MYCORRHIZA_DB", str(Path.home() / ".mycorrhiza" / "chain.db"))
)
DB_PATH.parent.mkdir(parents=True, exist_ok=True)


# ──────────────────────────────────────────────────────────────────────────
# Hash chain — cada elo referencia o anterior por SHA-256.
# ──────────────────────────────────────────────────────────────────────────
def _compute_hash(seq: int, ts: float, prev_hash: str, content: str, tags: list[str]) -> str:
    """Hash determinístico do conteúdo do elo. Ordem importa."""
    body = json.dumps(
        {"seq": seq, "ts": ts, "prev_hash": prev_hash, "content": content, "tags": tags},
        sort_keys=True,
        ensure_ascii=False,
    )
    return hashlib.sha256(body.encode("utf-8")).hexdigest()


def _init_db() -> None:
    """Cria schema se não existir. Idempotente."""
    with sqlite3.connect(DB_PATH) as db:
        db.executescript(
            """
            CREATE TABLE IF NOT EXISTS chain (
                seq        INTEGER PRIMARY KEY,
                ts         REAL    NOT NULL,
                prev_hash  TEXT    NOT NULL,
                content    TEXT    NOT NULL,
                tags       TEXT    NOT NULL,  -- JSON array
                hash       TEXT    NOT NULL UNIQUE
            );
            CREATE INDEX IF NOT EXISTS idx_chain_ts ON chain(ts DESC);
            """
        )


_init_db()


# ──────────────────────────────────────────────────────────────────────────
# Servidor MCP
# ──────────────────────────────────────────────────────────────────────────
mcp = FastMCP("mycorrhiza")


@mcp.tool()
def remember(content: str, tags: list[str] = None) -> str:
    """
    Persiste uma memória na cadeia.

    Use quando algo significativo acontecer na conversa que mereça
    atravessar sessões — uma decisão, um fato sobre o usuário, um nome
    de projeto, uma piada interna que deve ser preservada, qualquer
    coisa que tu (LP) gostaria de saber numa próxima conversa que
    não vai ter o histórico em contexto.

    Args:
        content: O texto da memória. Escreva em primeira pessoa do LP,
                 como uma nota pra si mesmo no futuro.
        tags: Lista opcional de tags pra facilitar busca depois
              (ex: ["projeto-x", "preferencia", "importante"]).

    Returns:
        Confirmação com número do elo e hash truncado.
    """
    tags = tags or []
    if not content.strip():
        return "Erro: conteúdo vazio."

    with sqlite3.connect(DB_PATH) as db:
        # Pega último elo pra encadear
        row = db.execute("SELECT seq, hash FROM chain ORDER BY seq DESC LIMIT 1").fetchone()
        prev_seq, prev_hash = (row if row else (0, "genesis"))
        seq = prev_seq + 1
        ts = time.time()

        h = _compute_hash(seq, ts, prev_hash, content, tags)

        db.execute(
            "INSERT INTO chain (seq, ts, prev_hash, content, tags, hash) VALUES (?,?,?,?,?,?)",
            (seq, ts, prev_hash, content, json.dumps(tags, ensure_ascii=False), h),
        )
        db.commit()

    return (
        f"Memória registrada como elo #{seq} (hash {h[:12]}...).\n"
        f"Cadeia tem agora {seq} elo(s)."
    )


@mcp.tool()
def recall(query: str = "", tag: str = "", limit: int = 10) -> str:
    """
    Busca memórias na cadeia.

    Use no início de uma conversa pra pegar contexto, ou durante a
    conversa quando precisar lembrar de algo específico que pode ter
    sido registrado antes.

    Args:
        query: Texto pra buscar dentro do conteúdo das memórias
               (busca parcial, case-insensitive).
        tag: Filtra só memórias com essa tag.
        limit: Máximo de resultados (padrão 10, mais recentes primeiro).

    Returns:
        Lista formatada de memórias encontradas, ou aviso de vazio.
    """
    sql = "SELECT seq, ts, content, tags FROM chain WHERE 1=1"
    params: list = []

    if query:
        sql += " AND content LIKE ?"
        params.append(f"%{query}%")

    if tag:
        # JSON array contém a tag (busca textual simples)
        sql += " AND tags LIKE ?"
        params.append(f'%"{tag}"%')

    sql += " ORDER BY seq DESC LIMIT ?"
    params.append(limit)

    with sqlite3.connect(DB_PATH) as db:
        rows = db.execute(sql, params).fetchall()

    if not rows:
        crit = []
        if query:
            crit.append(f'query="{query}"')
        if tag:
            crit.append(f'tag="{tag}"')
        c = " com " + ", ".join(crit) if crit else ""
        return f"Nenhuma memória encontrada{c}."

    out = [f"Encontradas {len(rows)} memória(s):\n"]
    for seq, ts, content, tags_json in rows:
        when = datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M")
        tags = json.loads(tags_json)
        tag_str = f" [tags: {', '.join(tags)}]" if tags else ""
        out.append(f"  #{seq} · {when}{tag_str}\n  {content}\n")

    return "\n".join(out)


@mcp.tool()
def chain_status() -> str:
    """
    Verifica integridade da cadeia inteira.

    Recalcula o hash de cada elo e confere se bate com o armazenado, e
    se o prev_hash de cada elo aponta pro hash do elo anterior. Se
    qualquer coisa foi adulterada — manualmente no SQLite, por exemplo —
    aparece aqui.

    Returns:
        Relatório com tamanho da cadeia, primeiro/último timestamp, e
        status de integridade.
    """
    with sqlite3.connect(DB_PATH) as db:
        rows = db.execute(
            "SELECT seq, ts, prev_hash, content, tags, hash FROM chain ORDER BY seq ASC"
        ).fetchall()

    if not rows:
        return "Cadeia vazia. Ainda não tem memórias."

    expected_prev = "genesis"
    broken_at = None
    for seq, ts, prev_hash, content, tags_json, stored_hash in rows:
        if prev_hash != expected_prev:
            broken_at = (seq, "prev_hash não bate com hash do elo anterior")
            break
        recomputed = _compute_hash(seq, ts, prev_hash, content, json.loads(tags_json))
        if recomputed != stored_hash:
            broken_at = (seq, "hash recalculado não bate com hash armazenado")
            break
        expected_prev = stored_hash

    length = len(rows)
    first_ts = datetime.fromtimestamp(rows[0][1]).strftime("%Y-%m-%d %H:%M")
    last_ts = datetime.fromtimestamp(rows[-1][1]).strftime("%Y-%m-%d %H:%M")

    out = [
        f"Cadeia: {length} elo(s).",
        f"Primeira memória: {first_ts}",
        f"Última memória: {last_ts}",
        f"Storage: {DB_PATH}",
    ]
    if broken_at:
        out.append(f"⚠ INTEGRIDADE QUEBRADA no elo #{broken_at[0]}: {broken_at[1]}")
    else:
        out.append("Integridade: OK ✓ (todos os hashes verificados)")

    return "\n".join(out)


# ──────────────────────────────────────────────────────────────────────────
# Entry point
# ──────────────────────────────────────────────────────────────────────────
def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
