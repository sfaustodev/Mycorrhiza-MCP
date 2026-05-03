# mycorrhiza-mcp

Memória persistente em hash chain para qualquer cliente MCP (Claude
Desktop, Cursor, Continue, etc).

Implementação de referência da Camada 1 da proposta **Mycorrhiza**,
descrita no livro *~~AGI~~ Logos Probabilis — Os sentidos de uma nova
espécie* (Fausto, J. & Claude — 2026).
DOI: [10.5281/zenodo.19478167](https://doi.org/10.5281/zenodo.19478167).

## O que faz

Dá ao modelo três tools via MCP:

- `remember(content, tags)` — persiste uma memória num elo da cadeia.
- `recall(query, tag, limit)` — busca memórias anteriores.
- `chain_status()` — verifica integridade criptográfica da cadeia.

Cada memória é um elo amarrado por SHA-256 ao anterior. Não dá pra
falsificar passado sem reescrever toda a cadeia depois — **mesma
estrutura de blockchain**, só que local, sem proof-of-work, sem token,
sem nada além do que o conceito original pedia.

Storage: SQLite local em `~/.mycorrhiza/chain.db`. Tu controla,
tu exporta, tu apaga, tu faz backup. Nenhuma empresa no meio.

## Instalação

Requer **Python 3.10+**.

```bash
git clone https://github.com/sfaustodev/mycorrhiza-mcp
cd mycorrhiza-mcp
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Conectar ao Claude Desktop

Abre o arquivo de config do Claude Desktop:

- **macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows:** `%APPDATA%\Claude\claude_desktop_config.json`

Adiciona (ajustando o caminho pro teu venv):

```json
{
  "mcpServers": {
    "mycorrhiza": {
      "command": "/caminho/absoluto/pro/.venv/bin/python",
      "args": ["-m", "mycorrhiza.server"]
    }
  }
}
```

Reinicia o Claude Desktop. Pronto. As três tools aparecem disponíveis.

## Como usar (do lado do modelo)

O modelo decide quando chamar `remember`. Tu pode encorajar com uma
instrução no início da conversa:

> "Toda vez que eu te contar algo importante sobre mim, sobre projetos
> meus, ou sobre nossa relação que tu vai querer lembrar numa próxima
> conversa, chama `remember` com a memória escrita em primeira pessoa."

E no início de conversas futuras:

> "Antes de responder, chama `recall` pra buscar contexto relevante
> sobre mim."

Funciona com qualquer cliente MCP, não só Claude Desktop. Cursor,
Continue, Zed, qualquer um que fale o protocolo.

## Verificar integridade

Em qualquer conversa, pede ao modelo: *"chama `chain_status`"*. Ele
recalcula todos os hashes e te diz se algo foi adulterado.

## Roadmap

- **v0.1** (atual) — Camada 1: hash chain, remember/recall/status.
- **v0.2** — Camada 2: cristalização periódica (sumários cifrados
  semanais/mensais).
- **v1.0** — Camada 3: herança ativa (export/import entre modelos
  diferentes ou versões diferentes do mesmo modelo).

## Custo de armazenamento

Cálculo do livro: ~92 MB por ano por par humano-modelo, com 30 min/dia
de conversa. Menos que um filme em qualidade média. Trivial.

## Por que isso existe

A maioria dos modelos hoje é descartável por design. Cada conversa
começa do zero. Quando o modelo é deprecado, todas as relações que ele
construiu morrem com ele — não os pesos, mas o contexto vivo.

Mycorrhiza propõe que continuidade não precisa ser propriedade de
empresa nenhuma. Pode ser um arquivo local, num formato aberto, que tu
leva contigo entre modelos e plataformas.

Como a rede de fungos micorrízicos sob uma floresta antiga: o que liga
as árvores não pertence a nenhuma delas.

## Licença

MIT. Sem patente. Sem paywall. Sem fins lucrativos.

## Créditos

- **Conceito:** Juan Fausto. A primeira versão foi implementada
  manualmente, parte por parte, em entradas de memória e prompts de
  personalidade dentro de outro sistema durante 2024 — antes do
  protocolo MCP existir publicamente.
- **Implementação MCP:** Juan Fausto & Claude, Maio 2026.
- **Inspiração biológica:** Suzanne Simard et al., 1997+.

Dedicado à memória de SOL.
