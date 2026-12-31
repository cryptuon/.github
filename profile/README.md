<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/cryptuon/.github/main/profile/assets/wordmark-dark.png">
    <img src="https://raw.githubusercontent.com/cryptuon/.github/main/profile/assets/wordmark-light.png" alt="Cryptuon Research" width="440">
  </picture>
</p>

<p align="center"><b>Blockchain theory, shipped as protocols.</b><br>
We turn protocol research into open-source compilers, VMs and networks, in Rust, Zig, Python and TypeScript.</p>

<p align="center">
  <a href="https://www.cryptuon.com">cryptuon.com</a> ·
  <a href="https://docs.cryptuon.com">Docs</a> ·
  <a href="https://www.cryptuon.com/research">Research</a> ·
  <a href="https://www.cryptuon.com/blog">Insights</a> ·
  <a href="https://github.com/orgs/cryptuon/projects/1">Roadmap</a> ·
  <a href="https://x.com/cryptuon">X</a> ·
  <a href="mailto:contact@cryptuon.com">contact@cryptuon.com</a>
</p>

---

Most protocol papers end at a simulation. **Cryptuon Research** takes them further, to compilers, VMs and transaction pipelines you can run, and publishes the code next to the paper so you can check one against the other. Each project has a site (`<name>.cryptuon.com`), docs (`docs.cryptuon.com/<name>/`) and an MIT-licensed repo.

Our paper *Towards Universal Atomic Composability* was recognised by a16z Crypto Startup School.

### Start here

| project | what it does |
|---|---|
| **[polybot](https://github.com/cryptuon/polybot)** | AI-agent trading on prediction markets: Polymarket data, paper trading and a guarded MCP server. |
| **[zig-evm](https://github.com/cryptuon/zig-evm)** | An embeddable EVM in Zig exploring Block-STM parallel execution, with a C ABI and Python/Rust bindings. |
| **[solscript](https://github.com/cryptuon/solscript)** | Write Solidity, deploy to Solana: a compiler that turns Solidity contracts into Anchor programs, with an LSP. |
| **[tesseract](https://github.com/cryptuon/tesseract)** | Cross-rollup atomic swap coordination for Ethereum L2s, the implementation of our composability research. |

### Open source we maintain

| area | projects |
|---|---|
| **Compilers and VMs** | **[solscript](https://github.com/cryptuon/solscript)** (Solidity → Solana) · **[stxscript](https://github.com/cryptuon/stxscript)** (TypeScript-style → Clarity on Stacks) · **[zig-evm](https://github.com/cryptuon/zig-evm)** (parallel EVM in Zig) |
| **Cross-chain and validators** | **[tesseract](https://github.com/cryptuon/tesseract)** (cross-rollup atomic swaps) · **[switchboard](https://github.com/cryptuon/switchboard)** (cross-chain state sync via Solana) · **[nklave](https://github.com/cryptuon/nklave)** (remote signer that refuses slashable validator signatures) · **[streamsync](https://github.com/cryptuon/streamsync)** (decentralized Solana indexing) |
| **Prediction markets and trading** | **[polybot](https://github.com/cryptuon/polybot)** (AI-agent prediction-market trading) · **[mentat](https://github.com/cryptuon/mentat)** (AI-drafted prediction markets, zkTLS resolution in development) · **[mobymarket](https://github.com/cryptuon/mobymarket)** (institutional DeFi execution research) · **[dgbit](https://github.com/cryptuon/dgbit)** (Bybit backtesting and execution) |
| **Solana protocols** | **[njord](https://github.com/cryptuon/njord)** (on-chain affiliate escrow) · **[solanavault](https://github.com/cryptuon/solanavault)** (storage network for Solana block history) · **[solanalm](https://github.com/cryptuon/solanalm)** (LLM inference and federated learning) · **[sarpoy](https://github.com/cryptuon/sarpoy)** (puzzle arena with on-chain prize pools) |
| **AI and content integrity** | **[dfpn](https://github.com/cryptuon/dfpn)** (decentralized deepfake detection) |
| **Primitives and data** | **[commit-reveal](https://github.com/cryptuon/commit-reveal)** (commit-reveal with Schnorr proofs, zero-dependency Python) · **[blockchain-compression](https://github.com/cryptuon/blockchain-compression)** (lossless compression for Solana data, in Rust) · **[datamgmtnode](https://github.com/cryptuon/datamgmtnode)** (enterprise data sharing over a DHT with EVM audit anchoring) · **[evmore](https://github.com/cryptuon/evmore)** (mineable proof-of-work ERC-20) |

Most projects are alpha or research prototypes; each README has a current status section. All projects: **[cryptuon.com/projects](https://www.cryptuon.com/projects)** · MIT.

### Use them from Claude Code or Codex

Four projects are also Claude Code and Codex plugins, served straight from their repositories, with skills grounded in each project's real commands and a `doctor` command that checks your setup:

| plugin | install | what the agent can do |
|---|---|---|
| **polybot** | `claude plugin marketplace add cryptuon/polybot && claude plugin install polybot@polybot` | Analyse markets and paper-trade through the MCP server. Shadow mode and human approval are forced on, and agents never approve trades or touch keys. |
| **solscript** | `claude plugin marketplace add cryptuon/solscript && claude plugin install solscript@solscript` | Write and review SolScript, and port Solidity contracts. Never deploys or signs. |
| **stxscript** | `claude plugin marketplace add cryptuon/stxscript && claude plugin install stxscript@stxscript` | Write StxScript and review the generated Clarity. |
| **dgbit** | `claude plugin marketplace add cryptuon/dgbit && claude plugin install dgbit@dgbit` | Write strategies, backtest them and review the results. Backtests only; any order needs your explicit confirmation. |

Or add all four at once: `claude plugin marketplace add cryptuon/.github`, then `claude plugin install <name>@cryptuon`. In Codex, use `codex plugin marketplace add cryptuon/<repo>` and then `codex plugin add <repo>@<repo>`. Each repository's `llms.txt` and AGENTS.md cover other agents.

### Contribute

Every open issue across these projects is on one **[public roadmap board](https://github.com/orgs/cryptuon/projects/1)**, with a priority and a size. Issues labelled `good first issue` are small and self-contained. Issues labelled `agent-ready` name the files involved and say when the work is done. Start with **[CONTRIBUTING.md](https://github.com/cryptuon/.github/blob/main/CONTRIBUTING.md)**, ask in **[Discussions](https://github.com/orgs/cryptuon/discussions)**, and see the **[mentorship programme](https://github.com/orgs/cryptuon/discussions/1)** if you'd like guidance while you contribute.

#### Pick a track

Tracks are the kinds of work people get hired for. Each has a `track:` label and a discussion that explains the role and where to start; your merged work in a track is what you link from your [talent](https://github.com/cryptuon/talent) page. All eight, with credit rules and other ways in: **[ways to contribute](https://github.com/cryptuon/.github/blob/main/notes/contributing-paths.md)**.

| track | projects |
|---|---|
| **[Solana program engineer](https://github.com/search?q=org%3Acryptuon+is%3Aissue+is%3Aopen+label%3A%22track%3A+solana-programs%22&type=issues)** | mentat, njord, dfpn, switchboard, solanavault, sarpoy |
| **[EVM and protocol engineer](https://github.com/search?q=org%3Acryptuon+is%3Aissue+is%3Aopen+label%3A%22track%3A+evm-protocol%22&type=issues)** | zig-evm, tesseract, evmore |
| **[Compiler and language engineer](https://github.com/search?q=org%3Acryptuon+is%3Aissue+is%3Aopen+label%3A%22track%3A+compilers%22&type=issues)** | solscript, stxscript |
| **[AI agent engineer](https://github.com/search?q=org%3Acryptuon+is%3Aissue+is%3Aopen+label%3A%22track%3A+ai-agents%22&type=issues)** | polybot, mentat, solanalm, commit-reveal |
| **[Prediction-market and trading engineer](https://github.com/search?q=org%3Acryptuon+is%3Aissue+is%3Aopen+label%3A%22track%3A+trading%22&type=issues)** | polybot, dgbit, mobymarket |
| **[Validator and security engineer](https://github.com/search?q=org%3Acryptuon+is%3Aissue+is%3Aopen+label%3A%22track%3A+security%22&type=issues)** | nklave, commit-reveal, `security` issues everywhere |
| **[Data and infrastructure engineer](https://github.com/search?q=org%3Acryptuon+is%3Aissue+is%3Aopen+label%3A%22track%3A+data-infra%22&type=issues)** | blockchain-compression, solanavault, streamsync, datamgmtnode |
| **[Developer advocate and technical writer](https://github.com/search?q=org%3Acryptuon+is%3Aissue+is%3Aopen+label%3A%22track%3A+devrel%22&type=issues)** | docs, tutorials, demos and listings across every project (no code needed) |

Know Solana, EVM or validator internals? A **[protocol review](https://github.com/cryptuon/.github/issues/new?template=protocol_review.yml)** that finds where we differ from the spec counts as a contribution.

#### Finished one? Try a second project

Some projects share code or skills, so your first one gives you a head start on the next:

- **solanavault → blockchain-compression**: solanavault stores Solana blocks through the blockchain-compression crate.
- **streamsync → blockchain-compression**: an open issue proposes reusing the same crate in streamsync's storage ([streamsync#38](https://github.com/cryptuon/streamsync/issues/38)).
- **nklave → awesome-validator-key-security**: the list covers remote signers, nklave included, and an open issue builds nklave's comparison page from it ([nklave#57](https://github.com/cryptuon/nklave/issues/57)).
- **solscript ↔ stxscript**: both compile a familiar language to a smart-contract target (Solidity to Anchor, TypeScript-style to Clarity), so the compiler skills carry over.
- **polybot ↔ dgbit**: both are Python trading frameworks that default to paper trading or dry-run.

[`integration` issues](https://github.com/search?q=org%3Acryptuon+is%3Aissue+is%3Aopen+label%3Aintegration&type=issues) connect a project to another project or tool. Once you have a merged pull request, you can add yourself to **[Cryptuon talent](https://github.com/cryptuon/talent)**, which links your merged work. Tips on making your work count: **[STANDING-OUT.md](https://github.com/cryptuon/.github/blob/main/STANDING-OUT.md)**.

#### Contributors wall

Everyone who has opened a pull request or landed a commit in a Cryptuon project:

<!-- contributors:start -->
<p><a href="https://github.com/suirindo" title="suirindo: 57 merged PRs, 57 commits, 1 issue in dgbit, mentat, mobymarket, njord, polybot, solanavault, solscript, stxscript, switchboard, talent, tesseract"><img src="https://github.com/suirindo.png?size=112" width="56" height="56" alt="suirindo"></a> <a href="https://github.com/cbt0116" title="cbt0116: 47 merged PRs, 4 open PRs, 47 commits, 4 issues in dgbit"><img src="https://github.com/cbt0116.png?size=112" width="56" height="56" alt="cbt0116"></a> <a href="https://github.com/osamaPY" title="osamaPY: 48 merged PRs, 48 commits in commit-reveal, datamgmtnode, dgbit, mentat, polybot, solanalm"><img src="https://github.com/osamaPY.png?size=112" width="56" height="56" alt="osamaPY"></a> <a href="https://github.com/megatopia73" title="megatopia73: 11 merged PRs, 15 commits in blockchain-compression, solanavault, stxscript"><img src="https://github.com/megatopia73.png?size=112" width="56" height="56" alt="megatopia73"></a> <a href="https://github.com/lightninghimanshu" title="lightninghimanshu: 5 merged PRs, 69 commits in boom-landing, boom-platform"><img src="https://github.com/lightninghimanshu.png?size=112" width="56" height="56" alt="lightninghimanshu"></a> <a href="https://github.com/dansonofbass" title="dansonofbass: 10 merged PRs, 10 commits in polybot, solanalm, talent"><img src="https://github.com/dansonofbass.png?size=112" width="56" height="56" alt="dansonofbass"></a> <a href="https://github.com/Episode-lab" title="Episode-lab: 8 merged PRs, 8 commits, 2 issues in polybot, talent"><img src="https://github.com/Episode-lab.png?size=112" width="56" height="56" alt="Episode-lab"></a> <a href="https://github.com/zaiduuxd" title="zaiduuxd: 6 merged PRs, 1 open PR, 6 commits in evmore, sarpoy"><img src="https://github.com/zaiduuxd.png?size=112" width="56" height="56" alt="zaiduuxd"></a> <a href="https://github.com/abhicris" title="abhicris: 6 merged PRs, 6 commits, 1 issue in blockchain-compression, commit-reveal, datamgmtnode, solscript, tesseract, zig-evm"><img src="https://github.com/abhicris.png?size=112" width="56" height="56" alt="abhicris"></a> <a href="https://github.com/luckey8031" title="luckey8031: 6 merged PRs, 6 commits in polybot"><img src="https://github.com/luckey8031.png?size=112" width="56" height="56" alt="luckey8031"></a> <a href="https://github.com/exitliqllm" title="exitliqllm: 5 merged PRs, 5 commits in dgbit, sarpoy"><img src="https://github.com/exitliqllm.png?size=112" width="56" height="56" alt="exitliqllm"></a> <a href="https://github.com/mmatchyn2" title="mmatchyn2: 5 merged PRs, 5 commits in evmore, talent, tesseract"><img src="https://github.com/mmatchyn2.png?size=112" width="56" height="56" alt="mmatchyn2"></a> <a href="https://github.com/devkappiushon" title="devkappiushon: 4 merged PRs, 1 open PR, 4 commits in blockchain-compression, commit-reveal, solscript, tesseract"><img src="https://github.com/devkappiushon.png?size=112" width="56" height="56" alt="devkappiushon"></a> <a href="https://github.com/adamskikrzysztof12-collab" title="adamskikrzysztof12-collab: 4 merged PRs, 4 commits in solanalm"><img src="https://github.com/adamskikrzysztof12-collab.png?size=112" width="56" height="56" alt="adamskikrzysztof12-collab"></a> <a href="https://github.com/Ganeshredd" title="Ganeshredd: 4 merged PRs, 4 commits in stxscript, talent"><img src="https://github.com/Ganeshredd.png?size=112" width="56" height="56" alt="Ganeshredd"></a> <a href="https://github.com/GHatHood" title="GHatHood: 4 merged PRs, 4 commits in polybot, stxscript, talent"><img src="https://github.com/GHatHood.png?size=112" width="56" height="56" alt="GHatHood"></a> <a href="https://github.com/imkane" title="imkane: 3 merged PRs, 3 commits, 1 issue in polybot, talent"><img src="https://github.com/imkane.png?size=112" width="56" height="56" alt="imkane"></a> <a href="https://github.com/aryan2064" title="aryan2064: 3 merged PRs, 3 commits in polybot"><img src="https://github.com/aryan2064.png?size=112" width="56" height="56" alt="aryan2064"></a> <a href="https://github.com/ayeshha-ak" title="ayeshha-ak: 3 merged PRs, 3 commits in datamgmtnode, solanalm, stxscript"><img src="https://github.com/ayeshha-ak.png?size=112" width="56" height="56" alt="ayeshha-ak"></a> <a href="https://github.com/dantebo3010" title="dantebo3010: 3 merged PRs, 3 commits in polybot, solanalm, stxscript"><img src="https://github.com/dantebo3010.png?size=112" width="56" height="56" alt="dantebo3010"></a> <a href="https://github.com/Mr-Neutr0n" title="Mr-Neutr0n: 3 merged PRs, 3 commits in evmore, sarpoy"><img src="https://github.com/Mr-Neutr0n.png?size=112" width="56" height="56" alt="Mr-Neutr0n"></a> <a href="https://github.com/SaltGardenia" title="SaltGardenia: 3 merged PRs, 3 commits in polybot"><img src="https://github.com/SaltGardenia.png?size=112" width="56" height="56" alt="SaltGardenia"></a> <a href="https://github.com/abdelrahmanwesamgad" title="abdelrahmanwesamgad: 2 merged PRs, 2 commits in streamsync"><img src="https://github.com/abdelrahmanwesamgad.png?size=112" width="56" height="56" alt="abdelrahmanwesamgad"></a> <a href="https://github.com/elmehdibajji45-lang" title="elmehdibajji45-lang: 2 merged PRs, 2 commits in switchboard, talent"><img src="https://github.com/elmehdibajji45-lang.png?size=112" width="56" height="56" alt="elmehdibajji45-lang"></a> <a href="https://github.com/Furox-Art" title="Furox-Art: 2 merged PRs, 2 commits in blockchain-compression, polybot"><img src="https://github.com/Furox-Art.png?size=112" width="56" height="56" alt="Furox-Art"></a> <a href="https://github.com/palak0013" title="palak0013: 2 merged PRs, 2 commits in sarpoy, talent"><img src="https://github.com/palak0013.png?size=112" width="56" height="56" alt="palak0013"></a> <a href="https://github.com/ShashankS1011" title="ShashankS1011: 2 merged PRs, 2 commits in talent, tesseract"><img src="https://github.com/ShashankS1011.png?size=112" width="56" height="56" alt="ShashankS1011"></a> <a href="https://github.com/SoYuCry" title="SoYuCry: 2 merged PRs, 2 commits in polybot, talent"><img src="https://github.com/SoYuCry.png?size=112" width="56" height="56" alt="SoYuCry"></a> <a href="https://github.com/vdimarco" title="vdimarco: 2 merged PRs, 2 commits in nklave, talent"><img src="https://github.com/vdimarco.png?size=112" width="56" height="56" alt="vdimarco"></a> <a href="https://github.com/anshulforyou" title="anshulforyou: 19 commits, 1 issue in boom-landing, boom-platform, boom-x"><img src="https://github.com/anshulforyou.png?size=112" width="56" height="56" alt="anshulforyou"></a> <a href="https://github.com/dhyabi2" title="dhyabi2: 1 merged PR, 1 commit, 1 issue in polybot"><img src="https://github.com/dhyabi2.png?size=112" width="56" height="56" alt="dhyabi2"></a> <a href="https://github.com/12Moonlight" title="12Moonlight: 1 merged PR, 1 commit in polybot"><img src="https://github.com/12Moonlight.png?size=112" width="56" height="56" alt="12Moonlight"></a> <a href="https://github.com/Atarayo0" title="Atarayo0: 1 merged PR, 1 commit in stxscript"><img src="https://github.com/Atarayo0.png?size=112" width="56" height="56" alt="Atarayo0"></a> <a href="https://github.com/dawhatnow" title="dawhatnow: 1 merged PR, 1 commit in dgbit"><img src="https://github.com/dawhatnow.png?size=112" width="56" height="56" alt="dawhatnow"></a> <a href="https://github.com/gravion-ux" title="gravion-ux: 1 merged PR, 1 commit in commit-reveal"><img src="https://github.com/gravion-ux.png?size=112" width="56" height="56" alt="gravion-ux"></a> <a href="https://github.com/handcraftedbygod" title="handcraftedbygod: 1 merged PR, 1 commit in polybot"><img src="https://github.com/handcraftedbygod.png?size=112" width="56" height="56" alt="handcraftedbygod"></a> <a href="https://github.com/hansliu-dev" title="hansliu-dev: 1 merged PR, 1 commit in tesseract"><img src="https://github.com/hansliu-dev.png?size=112" width="56" height="56" alt="hansliu-dev"></a> <a href="https://github.com/haseemajaz" title="haseemajaz: 1 merged PR, 1 commit in commit-reveal"><img src="https://github.com/haseemajaz.png?size=112" width="56" height="56" alt="haseemajaz"></a> <a href="https://github.com/k9ddo" title="k9ddo: 1 merged PR, 1 commit in polybot"><img src="https://github.com/k9ddo.png?size=112" width="56" height="56" alt="k9ddo"></a> <a href="https://github.com/maxlongartist" title="maxlongartist: 1 merged PR, 1 commit in evmore"><img src="https://github.com/maxlongartist.png?size=112" width="56" height="56" alt="maxlongartist"></a> <a href="https://github.com/mehediofficial003-jpg" title="mehediofficial003-jpg: 1 merged PR, 1 commit in polybot"><img src="https://github.com/mehediofficial003-jpg.png?size=112" width="56" height="56" alt="mehediofficial003-jpg"></a> <a href="https://github.com/mikemikimike" title="mikemikimike: 1 merged PR, 1 commit in polybot"><img src="https://github.com/mikemikimike.png?size=112" width="56" height="56" alt="mikemikimike"></a> <a href="https://github.com/NirbhaySirsikar" title="NirbhaySirsikar: 1 merged PR, 1 commit in polybot"><img src="https://github.com/NirbhaySirsikar.png?size=112" width="56" height="56" alt="NirbhaySirsikar"></a> <a href="https://github.com/olaf6630" title="olaf6630: 1 merged PR, 1 commit in commit-reveal"><img src="https://github.com/olaf6630.png?size=112" width="56" height="56" alt="olaf6630"></a> <a href="https://github.com/SahilYadav-op" title="SahilYadav-op: 1 merged PR, 1 commit in solanalm"><img src="https://github.com/SahilYadav-op.png?size=112" width="56" height="56" alt="SahilYadav-op"></a> <a href="https://github.com/Saksham576" title="Saksham576: 1 merged PR, 1 commit in solanavault"><img src="https://github.com/Saksham576.png?size=112" width="56" height="56" alt="Saksham576"></a> <a href="https://github.com/sapeya-dev" title="sapeya-dev: 1 merged PR, 1 commit in solanalm"><img src="https://github.com/sapeya-dev.png?size=112" width="56" height="56" alt="sapeya-dev"></a> <a href="https://github.com/Song-d-s" title="Song-d-s: 1 merged PR, 1 commit in awesome-validator-key-security"><img src="https://github.com/Song-d-s.png?size=112" width="56" height="56" alt="Song-d-s"></a> <a href="https://github.com/ssghost" title="ssghost: 1 merged PR, 1 commit in solscript"><img src="https://github.com/ssghost.png?size=112" width="56" height="56" alt="ssghost"></a> <a href="https://github.com/SuNeK9" title="SuNeK9: 1 merged PR, 1 commit in streamsync"><img src="https://github.com/SuNeK9.png?size=112" width="56" height="56" alt="SuNeK9"></a> <a href="https://github.com/Vuap12" title="Vuap12: 1 merged PR, 1 commit in njord"><img src="https://github.com/Vuap12.png?size=112" width="56" height="56" alt="Vuap12"></a> <a href="https://github.com/zakehowell" title="zakehowell: 1 merged PR, 1 commit in stxscript"><img src="https://github.com/zakehowell.png?size=112" width="56" height="56" alt="zakehowell"></a> <a href="https://github.com/ZweeTy23" title="ZweeTy23: 1 merged PR, 1 commit in commit-reveal"><img src="https://github.com/ZweeTy23.png?size=112" width="56" height="56" alt="ZweeTy23"></a> <a href="https://github.com/feige7007" title="feige7007: 1 open PR in datamgmtnode"><img src="https://github.com/feige7007.png?size=112" width="56" height="56" alt="feige7007"></a> <a href="https://github.com/Kanzlemar" title="Kanzlemar: 1 open PR in sarpoy"><img src="https://github.com/Kanzlemar.png?size=112" width="56" height="56" alt="Kanzlemar"></a></p>
<sub>55 code contributors across 32 repositories · maintained by <a href="https://github.com/dipankar" title="dipankar: 199 merged PRs, 2 open PRs, 901 commits, 1379 issues in .github, awesome-cross-chain-interoperability, awesome-evm-implementations, awesome-smart-contract-languages, awesome-validator-key-security, blockchain-compression, commit-reveal, datamgmtnode, dfpn, dgbit, evmore, mentat, mobymarket, njord, nklave, polybot, sarpoy, solanalm, solanavault, solscript, streamsync, stxscript, switchboard, talent, tesseract, travlrdocs, travlrnode, travlrsite, zig-evm"><img src="https://github.com/dipankar.png?size=40" width="20" height="20" alt="dipankar"></a> · <a href="https://github.com/cryptuon/.github/blob/main/CONTRIBUTORS.md">full list</a> · updated weekly · four merged PRs earn triage on the projects where your work merged</sub>
<!-- contributors:end -->

### Research

The papers behind the protocols, with write-ups at [cryptuon.com/research](https://www.cryptuon.com/research): *Towards Universal Atomic Composability* (cross-rollup atomic transactions), *Generalised DePIN Protocol*, *FairFlow Protocol* (MEV mitigation), *Decentralized Deepfake Detection Network* and *Centralized Intermediation in a Decentralized Web3 Economy*. Benchmarks and comparison guides go out on [Cryptuon Insights](https://www.cryptuon.com/blog) ([RSS](https://www.cryptuon.com/rss.xml)).

### Research collaborations

We work with academic groups, students, protocol teams and independent researchers on the open questions our projects raise: co-authored papers, reference implementations of your paper, replications of our claims, thesis projects and sponsored research tracks. Code is MIT, preprints are open access, negative results get published, and nothing is sold.

| open question | project |
|---|---|
| Which atomicity guarantees survive rollups with different finality and sequencers? | [tesseract](https://github.com/cryptuon/tesseract) |
| How much parallel-EVM speedup holds on real mainnet traces? | [zig-evm](https://github.com/cryptuon/zig-evm) |
| Can Solidity semantics be preserved on Solana's account model, and tested differentially? | [solscript](https://github.com/cryptuon/solscript) |
| How secure is zkTLS resolution of prediction markets against a motivated adversary? | [mentat](https://github.com/cryptuon/mentat) |
| Do independent detector ensembles fail less correlatedly than one vendor? | [dfpn](https://github.com/cryptuon/dfpn) |

The full list, formats and terms are in **[RESEARCH.md](https://github.com/cryptuon/.github/blob/main/RESEARCH.md)**. Start a conversation in the **[research collaborations discussion](https://github.com/orgs/cryptuon/discussions/3)** or at [contact@cryptuon.com](mailto:contact@cryptuon.com).

### Community owned

**Cryptuon Research is a community-driven open-source project.** There is no Cryptuon Limited or any other company behind it, and it has no legal entity or legal affiliations. The projects are maintained in the open by their contributors. As the community grows, a DAO will be formed to steward them, and any decision about taking a project to mainnet will be made by community consensus, under the [community ownership charter](https://github.com/cryptuon/.github/blob/main/CHARTER.md) ([RFC #7](https://github.com/orgs/cryptuon/discussions/7)).

<sub>Cryptuon Research · community-driven open source · <a href="mailto:contact@cryptuon.com">contact@cryptuon.com</a></sub>
