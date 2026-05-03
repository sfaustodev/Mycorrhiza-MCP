# Contributing to mycorrhiza-mcp

Thank you for considering contributing. This project is small, open source, and built on a clear philosophical foundation. Contributions that align with that foundation are very welcome.

## Philosophy first

Before opening a pull request, understand the core principles. They are non-negotiable.

**1. Local first.** All persistent data lives on the user machine. No cloud sync, no telemetry, no analytics. If a feature requires sending data anywhere, it does not belong in the core.

**2. Open protocol.** The server speaks standard MCP. It must continue to work with any MCP client, present or future. No client-specific code paths.

**3. Cryptographic integrity by default.** The hash chain is not optional. Any feature that bypasses or weakens chain verification is rejected.

**4. Minimal dependencies.** Each new dependency must justify its presence. The current single dependency (`mcp[cli]`) is the floor, not the average.

**5. Continuity over convenience.** When a design choice trades user data ownership for ease of use, ownership wins.

## What contributions are wanted

### High priority

- **Layer 2: periodic crystallization.** Encrypted summaries written at configurable intervals (daily, weekly, monthly). Should produce a separate `crystals/` subdirectory under `~/.mycorrhiza/`.
- **Embedding-based recall.** Replace the current LIKE-based search with semantic search using `sentence-transformers` running fully local. No external API calls.
- **Compaction strategies.** As chains grow past tens of thousands of links, performance considerations emerge. Discussion and implementation welcome.
- **Tests.** The project has zero test coverage right now. Pytest-based unit tests for hash chain integrity, recall logic, and edge cases are valuable.

### Medium priority

- **Cross-client compatibility validation.** Documented working configurations for Cursor, Continue, Zed, and other MCP clients beyond Claude Desktop and Claude Code.
- **Windows support testing.** Current docs assume macOS or Linux. Windows users testing the install path and reporting issues are valuable.
- **Documentation translations.** Portuguese (Brazilian), Spanish, French, Mandarin, Japanese — any language helps the project reach more people.

### Layer 3 (future)

- **Inheritance export/import format.** Specification of how a chain gets packaged for transfer between models. Should be portable across model families (Claude, GPT, Gemini, Llama, others).
- **Cross-model integrity verification.** When a chain is imported into a new model, how does the new model verify it has not been tampered with during transfer.

## What contributions are not wanted

- **Telemetry, analytics, "anonymous usage statistics".** No.
- **Cloud sync features.** Out of scope. The whole point is local ownership.
- **Authentication systems for the local server.** Local means trusted. If you need authentication, you are looking for a remote variant which is a separate project.
- **UI applications.** This is a protocol-level tool. UIs belong in clients, not in this server.
- **Vendor-specific integrations.** No "Claude-only" features. No "OpenAI-only" features.

## How to contribute

### Reporting bugs

Open an issue with:

1. Your operating system and Python version (`python --version`)
2. The MCP client you are using and its version
3. The exact steps to reproduce
4. The full error message or unexpected behavior
5. Relevant log output from `~/Library/Logs/Claude/mcp-server-mycorrhiza.log` (or equivalent on your system)

### Proposing features

Open an issue first, before writing code. Describe:

1. The use case — what problem does this solve
2. The proposed approach
3. Whether it fits the philosophy section above
4. Estimated complexity

If the proposal aligns with the project direction, you will get feedback within a reasonable time and a green light to start working.

### Submitting pull requests

1. Fork the repository
2. Create a feature branch with a descriptive name (`feat/embedding-recall`, `fix/hash-collision-edge-case`)
3. Write the code
4. If your change touches the chain logic, add a test that would fail without your change
5. Update the README if your change affects user-facing behavior
6. Open the PR against `main` with a description that references the issue number

### Code style

- Python 3.10+ syntax features encouraged (match statements, structural pattern matching, etc.)
- Type hints on all public functions
- Docstrings explaining what and why, not how
- Keep functions short and single-purpose
- No unnecessary dependencies — if `stdlib` can do it, use `stdlib`

### Commit messages

Conventional Commits style preferred but not strictly enforced:

- `feat:` for new features
- `fix:` for bug fixes
- `docs:` for documentation changes
- `refactor:` for non-behavior-changing code changes
- `test:` for test additions or changes

## License

By contributing, you agree that your contributions will be licensed under the MIT License, the same as the rest of the project.

## Credit

Significant contributions will be acknowledged in the README credits section. The Mycorrhiza vision is collective — every node in the network strengthens the whole.

## Questions

Open an issue with the `question` label. Or reach out via the contact channels listed in the project's README.

Thanks for caring enough to contribute.

🍄
