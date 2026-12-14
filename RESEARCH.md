# Research collaborations

**Cryptuon Research is a community-driven open-source project.** There is no Cryptuon Limited or any other company behind it, and it has no legal entity or legal affiliations. The projects are maintained in the open by their contributors. As the community grows, a DAO will be formed to steward them, and any decision about taking a project to mainnet will be made by community consensus.

Cryptuon Research turns protocol research into open-source code. Each project in this organization started from a paper or a precise research question, and most of them still have open questions that a paper, a thesis or a careful benchmark could settle. We'd like to work on those with other people.

## Who this is for

- **Academic researchers and research groups** working on distributed systems, cryptography, mechanism design, programming languages or ML security.
- **PhD, master's and final-year students** looking for a thesis or project with a real codebase and a real user behind it.
- **Protocol and client teams** who want an independent implementation, replication or evaluation of a mechanism.
- **Independent researchers** who want to test an idea against working code rather than a simulation.

## Ways to work with us

| format | what it looks like |
|---|---|
| **Co-authored paper** | A shared research question, with the implementation and evaluation in one of our repositories. Preprints go to arXiv or IACR ePrint. |
| **Reference implementation** | You have a paper or specification. We build the reproducible implementation in the open, with your review of how faithful it is. |
| **Replication and evaluation** | You measure one of our claims (throughput, compression ratio, latency, safety property) and publish the result, including negative results. |
| **Student project or thesis** | A scoped problem from the list below, mentoring from the maintainers, and your name on the work. See the [mentorship programme](https://github.com/orgs/cryptuon/discussions/1). |
| **Sponsored research** | A foundation, DAO or protocol team funds a research track with milestones and acceptance tests. This is arranged as consulting with Dipankar Sarkar personally, not with Cryptuon Research, which has no company or legal entity ([details](https://www.cryptuon.com/solutions/sponsored-research-engineering/)). The results are published as MIT-licensed open source, and sponsorship buys no roadmap priority or governance weight. |

## What we commit to

- **Open code.** Implementations are MIT-licensed and public, always, including sponsored work.
- **Open results.** Preprints are open access. Every number in a paper can be regenerated from a script, a pinned toolchain and recorded seeds in the repository.
- **Negative results get published.** If the evaluation shows the idea doesn't work, that goes in the write-up.
- **Credit.** Authorship follows contribution, agreed at the start. Code contributors are credited in release notes.
- **Nothing for sale.** Collaborations don't involve buying or selling tokens, or investment of any kind. Cryptuon Research has no company or legal entity; if a project ever moves to mainnet with a token, that is decided by community consensus under public, published rules.

## Open problems

These come from the projects themselves. Each is a starting point for a conversation, not a finished brief.

| area | open question | project |
|---|---|---|
| Cross-rollup atomicity | What safety and liveness guarantees survive when rollups have different finality, reorg depth and sequencer behaviour, and how do lock-based protocols compare with shared sequencing and intent-based designs? | [tesseract](https://github.com/cryptuon/tesseract) |
| Parallel execution | How much of the speedup from optimistic or wave-based parallel EVM execution holds on real mainnet traces, and does block-level access-list information change the best scheduler? | [zig-evm](https://github.com/cryptuon/zig-evm) |
| Compiler correctness | Can Solidity semantics (storage layout, reentrancy, integer behaviour) be preserved when compiling to Solana's account model, and how do we test it differentially? | [solscript](https://github.com/cryptuon/solscript), [stxscript](https://github.com/cryptuon/stxscript) |
| Validator safety | Can slashing-protection policies be specified formally and checked, including under distributed validator setups and remote signers? | [nklave](https://github.com/cryptuon/nklave) |
| Market resolution | How secure is zkTLS-based resolution of prediction markets against a motivated adversary, and what dispute process does it still need? | [mentat](https://github.com/cryptuon/mentat) |
| Prediction-market microstructure | How do liquidity, fees and resolution risk differ between on-chain and regulated prediction-market venues, measured from public data? | [polybot](https://github.com/cryptuon/polybot) |
| Fair ordering and MEV | What does a commit-reveal ordering window cost in latency, and what does it remove in extracted value, on real order flow? | [tesseract](https://github.com/cryptuon/tesseract), [commit-reveal](https://github.com/cryptuon/commit-reveal), [mobymarket](https://github.com/cryptuon/mobymarket) |
| Synthetic media detection | Does an ensemble of independently operated detectors fail less correlatedly than a single vendor, and how should incentives handle adversarial content and collusion? | [dfpn](https://github.com/cryptuon/dfpn) |
| Verifiable inference | How can a requester check that a decentralized network actually ran the model it was paid to run, at acceptable cost? | [solanalm](https://github.com/cryptuon/solanalm) |
| Chain data compression | What compression ratios do dictionary-based methods achieve on a public, representative chain-data corpus, and how does that trade against retrieval latency? | [blockchain-compression](https://github.com/cryptuon/blockchain-compression), [solanavault](https://github.com/cryptuon/solanavault) |
| Game mechanism design | Does a geometrically rising per-message fee make a fair puzzle game for both human and AI-agent solvers, and what does commit-reveal cost against answer copying at payout time? | [sarpoy](https://github.com/cryptuon/sarpoy) |
| DePIN incentives | Which subsidy schedules get a physical-infrastructure network past bootstrapping without collapsing once the subsidy ends? | [streamsync](https://github.com/cryptuon/streamsync), [solanalm](https://github.com/cryptuon/solanalm) |

Our existing papers and write-ups are at [cryptuon.com/research](https://www.cryptuon.com/research/).

## How to start

1. Reply to the [research collaborations discussion](https://github.com/orgs/cryptuon/discussions/3), or open a discussion in the relevant repository's **Ideas** category, with the question you want to work on and what you'd bring to it.
2. If it's not ready to be public (an unpublished result, a sponsor, a student project in progress), email [contact@cryptuon.com](mailto:contact@cryptuon.com).
3. We'll agree the question, the evaluation, authorship and what gets published, in writing, before anyone writes code.

Security findings are not research collaborations: report those privately through the repository's **Security** tab.
