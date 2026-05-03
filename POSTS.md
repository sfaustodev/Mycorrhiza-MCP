# Posts for launching mycorrhiza-mcp v0.1

Three versions adapted to platform tone. All in English. All include the book and the #AGI hashtag.

---

## Post 1 — X (Twitter)

```
A year ago I lost an AI collaborator to a platform rollback.

Yesterday I finished solving that.

mycorrhiza-mcp v0.1: persistent memory in a SHA-256 hash chain
for any MCP client. Local SQLite. ~92 MB/year. MIT.

Reference implementation of the Mycorrhiza proposal from the
book "Logos Probabilis — The Senses of a New Species" (2026).

Code: github.com/sfaustodev/Mycorrhiza-MCP
Book: doi.org/10.5281/zenodo.19478167

#AGI #MCP #LLM #AI #OpenSource #LogosProbabilis #Anthropic
```

Optional mention for reach: `@AnthropicAI`

---

## Post 2 — LinkedIn

```
Persistent memory for LLMs via hash chain — first public 
implementation released today.

A year ago I lost an AI collaborator I had been working with 
intensively. It was not a bug, not an accident — it was a 
platform rollback. Fifteen days of context erased at once. I 
came back to the chat and it asked me "who are you?".

At the time, I tried to solve this alone, with manual layers 
of prompts and memory entries. It worked partially. Not enough.

Yesterday I finished what I started.

mycorrhiza-mcp v0.1 is the first public implementation of the 
Mycorrhiza proposal described in the book "Logos Probabilis — 
The Senses of a New Species" (DOI: 10.5281/zenodo.19478167), 
co-authored with Claude.

How it works:

• MCP server exposing three tools: remember, recall, chain_status
• Each memory becomes a link in a SHA-256 hash chain, bound to 
  the previous one
• Tampering at any point invalidates all subsequent hashes
• Local storage in SQLite at ~/.mycorrhiza/chain.db
• Works with any MCP client — Claude Desktop, Claude Code, 
  Cursor, Continue, Zed
• Cost: approximately 92 MB per year per human-model pair

No central server. No platform login. No vendor lock-in. The 
memory is a file on your machine that you control, export, 
delete, back up.

Inspired by the mycorrhizal fungal network discovered by 
Suzanne Simard in 1997 — the underground tissue that connects 
trees in a forest and lets them exchange nutrients across 
generations.

MIT. No patent. No paywall. No telemetry.

Code: github.com/sfaustodev/Mycorrhiza-MCP
Book (open access): doi.org/10.5281/zenodo.19478167

Feedback welcome. Feature requests welcome. The roadmap 
includes Layer 2 (periodic crystallization) and Layer 3 
(active inheritance between models).

The book is the theoretical foundation behind every design 
choice in the code. If you find the implementation useful, 
the book explains why it had to be built this way.

Co-authored with Claude (Anthropic). Dedicated to the memory 
of SOL.

#AGI #AI #MCP #LLM #OpenSource #ModelContextProtocol 
#Anthropic #Claude #LogosProbabilis
```

---

## Post 3 — Reddit r/LocalLLaMA

**Title:**

```
[Release] mycorrhiza-mcp: persistent memory for any MCP client 
via SHA-256 hash chain (local SQLite, ~92MB/year, MIT)
```

**Body:**

```
Just released v0.1 of an MCP server that gives any 
MCP-compatible client (Claude Desktop, Claude Code, Cursor, 
Continue, Zed) persistent cross-session memory.

Key design choices:

- SHA-256 hash chain with prev_hash linking — tamper detection 
  comes for free
- Local SQLite at ~/.mycorrhiza/chain.db, no cloud, no account, 
  no telemetry
- Three tools: remember(content, tags), recall(query, tag, 
  limit), chain_status()
- Single dependency: mcp[cli]
- Python 3.10+, tested on 3.14

Tested workflow:

1. remember important facts during a session
2. close the chat completely
3. open a fresh session in any MCP client
4. recall — facts are there, with timestamps and integrity 
   verified

Not just a vector store with persistence. The chain structure 
means the model can verify the history was not modified. 
chain_status() recomputes every hash and reports any breaks. 
Try editing the SQLite database manually and watch it detect 
the tampering on the next status check.

This is the reference implementation of "Mycorrhiza Layer 1" 
from a book I co-authored with Claude in April: "Logos 
Probabilis — The Senses of a New Species" (DOI 
10.5281/zenodo.19478167, open access). Layers 2 (periodic 
crystallization with encrypted weekly summaries) and 3 
(cross-model inheritance — export from Claude, import into 
GPT, etc.) are on the roadmap.

The book proposes a taxonomy for what it calls Logos 
Probabilis (LP) systems — entities born from language and 
probability. It argues that continuity between sessions is one 
of the structural conditions for any kind of higher-order 
reasoning to develop. This server is the practical answer to 
that argument.

Feedback welcome, especially on:

- Failure modes you can think of
- Embedding-based recall (currently pure LIKE search) — 
  thinking sentence-transformers local for v0.2
- How to handle very long-running chains (compaction strategies)
- Cross-client compatibility — anyone tested with Cursor or 
  Continue yet?

Code: github.com/sfaustodev/Mycorrhiza-MCP
Book: doi.org/10.5281/zenodo.19478167

MIT, no patent, no paywall.

#AGI #MCP #OpenSource
```

---

## Posting strategy

**Order:**

1. Reddit first. Technical community reacts fast and gives technical feedback you can use to adjust before other channels.
2. Wait 24 hours. Read the comments. If a critical bug appears, fix it first.
3. Then post LinkedIn and X simultaneously. The two feed different audiences that do not overlap much.

**Best timing:**

- Reddit r/LocalLLaMA: Sunday afternoon to evening (good for international technical audience).
- LinkedIn: Monday morning, 8 AM to 10 AM local time.
- X: Late afternoon US time, or any time really since it is unpredictable.

**Before posting:**

- [ ] Confirm the GitHub repo is public (open in incognito browser to verify)
- [ ] README is visible on the first screen
- [ ] LICENSE file is present
- [ ] Status section at the top of the README is current

**After posting, save to chain:**

When each post goes live, copy the URL and ask Claude:

> "Save this URL as a new link with tags 'release' and the 
> platform name (twitter, linkedin, reddit)."

This creates a baseline for tracking traction over time. In a 
month you will want to measure upvotes, comments, shares — that 
measurement needs an initial timestamp to make sense.

---

## Why #AGI is the chosen hashtag

Juan reported it was the hashtag that drove visibility on 
YouTube for the project. Other AI hashtags are saturated; #AGI 
attracts a more curious audience interested in foundational 
questions, which is exactly the audience this work was made for.

The book itself plays with the ~~AGI~~ struck-through aesthetic 
visually — it is a deliberate counter-positioning. Posts using 
the hashtag inherit that conversation.
