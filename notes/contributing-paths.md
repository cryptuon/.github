← [Cryptuon Research on GitHub](https://github.com/cryptuon)

# Ways to contribute

Every open issue across our projects is on one public board: **[Cryptuon roadmap](https://github.com/orgs/cryptuon/projects/1)**, with a priority and a size for each. Comment on an issue to claim it and it's assigned to you.

## Pick a track

Tracks are the kinds of work people get hired for. Each has a `track:` label on its issues and a discussion that explains the role, what you'll learn, and where to start. Your merged work in a track is what you link from your [talent](https://github.com/cryptuon/talent) page.

| track | the role | projects | issues |
|---|---|---|---|
| **Solana program engineer** | Anchor programs, PDAs, CPIs, account validation, LiteSVM tests | mentat, njord, dfpn, switchboard, solanavault, sarpoy | [`track: solana-programs`](https://github.com/search?q=org%3Acryptuon+is%3Aissue+is%3Aopen+label%3A%22track%3A+solana-programs%22&type=issues) |
| **EVM and protocol engineer** | opcodes, gas accounting, state tests, Vyper contracts, cross-rollup protocols | zig-evm, tesseract, evmore | [`track: evm-protocol`](https://github.com/search?q=org%3Acryptuon+is%3Aissue+is%3Aopen+label%3A%22track%3A+evm-protocol%22&type=issues) |
| **Compiler and language engineer** | parsers, type checkers, code generation, language servers | solscript, stxscript | [`track: compilers`](https://github.com/search?q=org%3Acryptuon+is%3Aissue+is%3Aopen+label%3A%22track%3A+compilers%22&type=issues) |
| **AI agent engineer** | MCP servers, LLM pipelines, agent guardrails, OpenAI-compatible gateways | polybot, mentat, solanalm, commit-reveal | [`track: ai-agents`](https://github.com/search?q=org%3Acryptuon+is%3Aissue+is%3Aopen+label%3A%22track%3A+ai-agents%22&type=issues) |
| **Prediction-market and trading engineer** | venue adapters, paper trading, backtests, risk limits, execution | polybot, dgbit, mobymarket | [`track: trading`](https://github.com/search?q=org%3Acryptuon+is%3Aissue+is%3Aopen+label%3A%22track%3A+trading%22&type=issues) |
| **Validator and security engineer** | slashing protection, key handling, signatures, hardening, audits | nklave, commit-reveal, and `security` issues everywhere | [`track: security`](https://github.com/search?q=org%3Acryptuon+is%3Aissue+is%3Aopen+label%3A%22track%3A+security%22&type=issues) |
| **Data and infrastructure engineer** | indexing, compression, storage, P2P networking, RPC conformance | blockchain-compression, solanavault, streamsync, datamgmtnode | [`track: data-infra`](https://github.com/search?q=org%3Acryptuon+is%3Aissue+is%3Aopen+label%3A%22track%3A+data-infra%22&type=issues) |
| **Developer advocate and technical writer** | docs that match the code, tutorials, demo recordings, listings | every project; no code needed for most issues | [`track: devrel`](https://github.com/search?q=org%3Acryptuon+is%3Aissue+is%3Aopen+label%3A%22track%3A+devrel%22&type=issues) |

## Other ways in

- **New here?** Take a [good first issue](https://github.com/search?q=org%3Acryptuon+is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22&type=issues) in your track.
- **Build with coding agents?** [`agent-ready` issues](https://github.com/search?q=org%3Acryptuon+is%3Aissue+is%3Aopen+label%3Aagent-ready&type=issues) name the files involved and say exactly when the work is done. You're responsible for the change: read it, run the tests, and say in the PR that an agent helped.
- **Review a protocol.** If you know Solana, EVM or validator internals, read a program, a gas rule or a signing policy against the spec and tell us where it's wrong, with the **Protocol review** issue form in [cryptuon/.github](https://github.com/cryptuon/.github/issues/new?template=protocol_review.yml). A confirmed finding is a contribution. Anything exploitable goes through private vulnerability reporting instead (Security tab in the repository).
- **Researcher or student?** See [open research questions](https://github.com/orgs/cryptuon/discussions) and [RESEARCH.md](../RESEARCH.md). A notebook, benchmark or write-up is a contribution.
- **Connect two projects.** [`integration` issues](https://github.com/search?q=org%3Acryptuon+is%3Aissue+is%3Aopen+label%3Aintegration&type=issues) wire one project into another (solanavault and streamsync on blockchain-compression, nklave and the validator-key list) or into a tool you already use.
- **Help people find the projects.** [`listing` and `visibility` issues](https://github.com/search?q=org%3Acryptuon+is%3Aissue+is%3Aopen+label%3Alisting&type=issues) ask you to add a project to a curated list, following that list's rules and disclosing that you're contributing here. No code needed.
- **Get hired for it.** Once you have a merged contribution, add yourself to **[cryptuon/talent](https://github.com/cryptuon/talent)**.

## Credit

Credit is by GitHub handle, and every kind of contribution counts:

| you did | you're credited |
|---|---|
| a merged pull request | the org wall, the project's contributors section, and its release notes |
| an integration between two projects | the walls of **both** projects, plus the org wall |
| a listing that the list merges | the org wall and the project's wall (post the merged link on the issue) |
| a confirmed protocol review or audit finding | the project's release notes and the org wall |
| a research notebook, benchmark or write-up we link | the project's README or docs, and the org wall |

Every pull request gets a review. We aim for a first response within 48 hours and to merge small, green pull requests the same day. Read [how to contribute](../CONTRIBUTING.md) and [how to stand out](../STANDING-OUT.md), and ask anything in [Discussions](https://github.com/orgs/cryptuon/discussions).
