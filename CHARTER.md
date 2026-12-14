# Cryptuon Research community ownership and tokenomics charter

Status: **RFC, open for community comment** ([discussion #7](https://github.com/orgs/cryptuon/discussions/7)). It becomes binding only once the community adopts it. Nothing here is an offer, a sale, or a promise of value.

## Who decides
Cryptuon Research is a community-driven open-source project. There is no Cryptuon Limited or any other company,
and no legal entity or legal affiliations. As the community grows, a DAO will be formed to steward the projects.
**No project goes to mainnet, and no token is created, until the community reaches consensus** on it: first
through public RFC discussion among contributors, and once the DAO exists, through its governance.

## Purpose
Some Cryptuon projects are protocols that only work as live networks: operators, stakers, curators and users
coordinating on-chain. For those, the community may decide to launch on mainnet, with ownership held entirely by the people who build and
run them. This charter sets the rules every such launch must follow, so that ownership is earned by useful work
and the protocol, not a token price, is the point.

## 1. Utility first
- A project gets a token **only if the protocol needs one** to function: staking that secures a service
  (with slashing), payment for a metered service, bonds that make disputes costly, or governance of protocol
  parameters. "Fundraising" and "community" are not utilities.
- If a protocol works without a token, it launches without one. Contribution is then recognised through
  governance rights, credit and maintainer roles instead.
- Libraries, compilers and off-chain tools never get a token.
- **The default for every project is tokenless.** A token is added only if a project-specific RFC shows a real
  utility the protocol cannot get from SOL, ETH or USDC, and the community reaches consensus on it.

## 2. No sale, no insiders
- **No presale, private sale, seed round, ICO, IDO, launchpad or token sale of any kind**, by Cryptuon or anyone
  acting for it. Tokens are earned, never bought from the project.
- **No investor, advisor or team allocation** outside the rules below. No hidden or pre-mined balances.
- **No market-making agreements, listing deals, paid promotion or price targets.** We will not discuss price.

## 3. How ownership is earned
Every token that exists is minted to one of these, under rules published before launch:
| pool | earned by | indicative share |
|---|---|---|
| **Protocol participants** | measured work the protocol needs: serving queries, running detection, curating, providing liquidity, operating relayers, emitted per verified unit of work | majority (≥ 60%) |
| **Contributors** | merged, reviewed contributions (code, docs, audits, research, operations), scored by a published formula (size, priority, review) from the public contribution ledger | ≤ 25% |
| **Community treasury** | controlled by on-chain governance from day one, for audits, grants and bounties | remainder |
Shares are set per project in its launch spec, within these bounds.

## 4. The maintainer under the same rules
Dipankar Sarkar, as maintainer, earns **only through the contributor pool, under exactly the same formula,
vesting and caps as every other contributor**. There is no founder allocation, no carve-out and no separate
vesting. The same applies to every maintainer and core contributor.

Paid work that any contributor does outside the community, for example the consulting Dipankar Sarkar offers personally at [dipankar.co](https://www.dipankar.co), is separate from Cryptuon Research. It earns no extra allocation, no governance weight and no roadmap priority. ## 5. Anti-dump design
- **Vesting for everyone in the contributor pool:** 12-month cliff after mainnet, then linear over 36 months.
  Identical for maintainer and community.
- **Per-contributor cap** (e.g. no single address or person above 5% of total supply via the contributor pool).
- **Emissions follow work, not time:** participant emissions are tied to verified usage and fall as usage-based
  fees take over.
- **Fixed, published supply schedule.** Any change requires governance approval with a time delay.

## 6. Control and keys
- Mint, upgrade and admin authorities move to a public multisig at launch and then to on-chain governance;
  mint authority is renounced once the schedule is encoded on-chain.
- No owner powers that can mint outside the schedule, pause transfers, or seize balances. (evmore's current
  owner bridge-mint/pause is an example of what must be removed before any launch.)

## 7. Launch gates (all required before mainnet)
1. Every open P0 and security issue on the roadmap board closed.
2. Independent security audit published, findings fixed.
3. **Open AI-driven security audits.** Before mainnet, the community invites AI-driven security audits
   (AI code-review and audit agents, fuzzing and formal tools driven by AI, from any team that wants to take part) on the
   tagged release candidate. Rules:
   - exploitable findings are reported privately first (GitHub private vulnerability reporting) and published after the fix;
   - every report is then published in the repo (`audits/`), with the tool or agent, version, scope, commit and findings;
   - every finding gets a public issue and a triage outcome (fixed / accepted risk / false positive, with reasons);
   - audits are repeated on each release candidate, and any critical or high finding blocks launch until fixed;
   - AI audits add coverage; they do not replace the independent human audit in gate 2;
   - valid findings are recognised through the contribution ledger like any other contribution.
4. At least 8 weeks on devnet/testnet with public operators and a published incident log.
5. Threat model and trust assumptions documented in the repo.
6. Token launch spec (utility, pools, formula, vesting, caps, authorities) published as an RFC and open for at
   least 30 days of community comment.
7. Legal review for the relevant jurisdictions, commissioned by the community; tokens may be unavailable in some.
8. **Community consensus** to launch, recorded publicly (contributor RFC outcome; DAO vote once the DAO exists).

## 8. Contribution ledger
- Starts **1 January 2027** (or the date this charter is adopted), covering merged, reviewed work only.
- Public, append-only, per project: PR/issue, contributor, size, priority, reviewer, points.
- Disputes go to a public discussion; the formula can change only prospectively.
- Work done before adoption may be recognised retroactively only by a public, formula-based governance decision.

## 9. Always say plainly when there is no token value
Every project README, site and doc must state its token status in plain words, near the top or in its status
section: "This project has no token", or "Any token here is a draft design, not deployed, with no value; whether
it ever exists is a community decision." Draft contracts, test tokens, testnet mints and research tokens (e.g.
EVMORE's demo) are always labelled as having no real value. Never imply a token exists, is tradable, or will be
distributed when it isn't.

## 10. What this is not
- Not an investment. Tokens are protocol tools with no promised value, return or liquidity.
- Not a commitment to any timeline: launches happen when the gates pass, or not at all.
