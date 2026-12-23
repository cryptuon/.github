# Contributing to Cryptuon projects

Thanks for your interest. This guide applies to every repository in the [cryptuon](https://github.com/cryptuon) organization. Where a repository has its own CONTRIBUTING.md, that one takes precedence for anything repository-specific.

## Who runs this

**Cryptuon Research is a community-driven open-source project.** There is no Cryptuon Limited or any other company behind it, and it has no legal entity or legal affiliations. The projects are maintained in the open by their contributors. As the community grows, a DAO will be formed to steward them, and any decision about taking a project to mainnet will be made by community consensus, under the [community ownership charter](CHARTER.md) ([RFC #7](https://github.com/orgs/cryptuon/discussions/7)).

## Pick an issue

All open work is on the public roadmap board: **https://github.com/orgs/cryptuon/projects/1**

Each item has a **Priority** (P0 is most urgent, P2 least) and a **Size**:

- **S**: under two hours
- **M**: about a day
- **L**: several days

Labels tell you how ready an issue is for outside help:

| label | meaning |
|---|---|
| `good first issue` | Small and self-contained. A good way to learn a codebase. |
| `help wanted` | The maintainers would welcome a contribution. |
| `agent-ready` | The issue names the files involved and has clear "Done when" criteria, so a coding agent (or a person who likes a precise brief) can pick it up. |
| `benchmark` | Measure a performance or compression claim reproducibly, or correct it. |
| `integration` | Connects a project to another Cryptuon project or to an outside tool. A good second issue once you know one codebase. |

Not sure where to begin? Pick one of eight **tracks**, the kinds of work people get hired for (Solana programs, EVM and protocol, compilers, AI agents, trading, security, data and infrastructure, developer advocacy). Each has a `track:` label and a discussion with starter issues: see [ways to contribute](notes/contributing-paths.md).

Some issues are deliberately left without these labels. They usually need a decision from the maintainers, access to deployment keys, or a protocol design choice.

Before you start:

1. **Comment on the issue to claim it.** We assign it to you, so nobody duplicates the work. If you go quiet for a couple of weeks, someone else may pick it up. Claimed issues stay with people: coding agents we run don't take an issue someone has claimed.
2. If the issue is unclear, or you want to take a different approach, ask in the issue first.
3. For larger changes, new features or protocol changes, open a discussion in the repository's **Ideas** category before writing code.

## Make the change

1. Fork the repository and create a branch from `main`, for example `fix/123-short-description`.
2. Read the repository's `AGENTS.md` (or `CLAUDE.md`). It lists the build, test, lint and format commands, the project layout, and anything you should not touch.
3. Keep the change focused on one issue. Separate refactors from behaviour changes.
4. Add or update tests for any behaviour change.
5. Run the same checks CI runs before you push. These are in `.github/workflows/` and summarised in `AGENTS.md`. For most repositories:
   - Rust: `cargo fmt --all -- --check`, `cargo clippy --all-targets -- -D warnings`, `cargo test`
   - Solana programs (Anchor): `anchor build` and `anchor test` against a local validator
   - Python: the repository's lint and format commands (usually `ruff`) and `pytest`
   - Zig: `zig build` and `zig build test`
   - TypeScript: the `lint`, `typecheck` and `test` scripts in `package.json`

### Keys, funds and networks

- Never commit private keys, seed phrases, API keys or `.env` files, even test ones that look harmless.
- Tests must run against a local validator, a local node, a devnet/testnet, or mocks. They must never need mainnet funds or real exchange accounts.
- Trading code (polybot, dgbit, mobymarket) must default to paper trading or dry-run. Don't change a default in a way that could place a real order.

## Open a pull request

- Link the issue in the description (`Fixes #123`).
- Say what you changed, why, and how you tested it.
- Update docs when behaviour changes.
- Small PRs are reviewed faster than large ones.
- Do not edit benchmark figures, compression ratios or latency claims without a reproducible benchmark to back them.

Every pull request gets a review from the maintainer. Contributors are credited in release notes.

### Agent-assisted contributions

Pull requests written with the help of a coding agent are welcome. You are responsible for the change: read it, understand it, run the tests, and be ready to answer review questions about it. Mention in the PR that an agent helped.

## Credit

- Everyone with a merged or open pull request appears on the contributors wall on the [organization page](https://github.com/cryptuon) and in [CONTRIBUTORS.md](CONTRIBUTORS.md), and contributors are credited in release notes.
- Once you have a merged pull request, you can add yourself to [Cryptuon talent](https://github.com/cryptuon/talent) ([how to join](https://github.com/cryptuon/talent/blob/main/JOINING.md)). Your page links your merged pull requests.
- Integrations, listings, protocol reviews and research count too; see the [credit table](notes/contributing-paths.md#credit).
- Every pull request gets a review: we aim for a first response within 48 hours and to merge small, green pull requests the same day.
- Want your work to count for more? Read [Standing out as a Cryptuon contributor](STANDING-OUT.md).

## Becoming a regular contributor

Everyone with a merged or open pull request appears on the [contributors wall](CONTRIBUTORS.md), which updates weekly.

After **four merged pull requests**, we'll invite you to the `contributors` team. (The first three outside members were invited earlier, at the maintainers' discretion; from then on, four merged pull requests is the bar.) It gives you triage access on each repository where you've had a pull request merged (and on new ones as your first PR lands there): you can label, assign and close issues, you get a first look at new `agent-ready` work, and you're asked to review RFCs. Write access to a repository is separate. It comes later, from sustained ownership of one project, and release credentials always stay with the maintainers. Team members who have been inactive for six months are thanked and removed, and are welcome back any time.

## Mentorship

If you'd like ongoing guidance while you contribute, see the [Open Source Mentorship Programme](https://github.com/orgs/cryptuon/discussions/1).

## Research collaborations

If you want to work on one of the open research questions behind these projects (a paper, a thesis, a replication of one of our claims), see [RESEARCH.md](RESEARCH.md).

## Security issues

Please do **not** report security vulnerabilities in public issues or discussions. This matters more than usual here: several projects handle signing keys, escrowed funds or trading credentials. Use private vulnerability reporting instead: open the repository's **Security** tab and choose **Report a vulnerability**. Only the maintainers can see the report, and we will work with you on a fix and a coordinated disclosure. If that isn't possible, email [contact@cryptuon.com](mailto:contact@cryptuon.com).

## AI-driven security audits

We invite AI-driven security audits of any Cryptuon project: AI review and audit agents, and AI-driven fuzzing or formal tools. Before any project goes to mainnet, open AI audits of its release candidate are a launch gate, alongside an independent human audit. If your audit finds something exploitable, report it privately first (Security tab, **Report a vulnerability**); once it's fixed, publish the full report in the repository's `audits/` folder with the tool or agent, version, scope, commit and findings. Every finding gets a public issue and a triage outcome, and valid findings count as contributions.

## Questions

Ask in the repository's **Q&A** discussions, or in the [organization Q&A](https://github.com/orgs/cryptuon/discussions/categories/q-a) for anything that spans projects.

## Code of conduct

Everyone taking part is expected to follow the [Code of Conduct](CODE_OF_CONDUCT.md).

## License

By contributing, you agree that your contributions are licensed under the MIT license, which all Cryptuon projects use.
