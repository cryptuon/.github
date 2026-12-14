# Release secrets standard

Every project releases with the same secret names. Setting up a new project then means inheriting the organisation's secrets rather than inventing new ones.

## Prefer no secret at all

Where a registry supports **trusted publishing** (OpenID Connect from GitHub Actions), use it instead of a long-lived token. Each package is configured once on the registry's website, and the workflow needs `permissions: id-token: write`.

| Registry | How to publish | Secret needed |
|---|---|---|
| PyPI | `pypa/gh-action-pypi-publish` with a trusted publisher on pypi.org (environment `pypi`) | none |
| crates.io | `rust-lang/crates-io-auth-action` with a trusted publisher on crates.io | none (fallback: `CARGO_REGISTRY_TOKEN`) |
| npm | `npm publish --provenance` with a trusted publisher on npmjs.com | none (fallback: `NPM_TOKEN`) |
| GitHub Container Registry | `docker/login-action` with `GITHUB_TOKEN` and `packages: write` | none |
| GitHub Pages / docs | `actions/deploy-pages` with `pages: write` and `id-token: write` | none |

## Standard secret names

Set these once as **organisation secrets** so every repository inherits them.

| Secret | What it is | Used for |
|---|---|---|
| `CARGO_REGISTRY_TOKEN` | crates.io API token scoped to `publish-update` for the organisation's crates | `cargo publish` until trusted publishing is configured |
| `NPM_TOKEN` | npm granular access token, publish rights on the organisation's packages | `npm publish` until trusted publishing is configured |
| `PACKAGE_REPOS_TOKEN` | Fine-grained personal access token with **Contents: read and write** on the organisation's package repositories only (Homebrew tap and similar) | Updating formulae and manifests after a release |
| `DOCKERHUB_USERNAME`, `DOCKERHUB_TOKEN` | Docker Hub user and access token | Only for projects that also publish to Docker Hub; prefer GHCR |
| `<PROJECT>_SIGNING_KEY` | Project-specific signing key, e.g. `NKLAVE_SIGNING_KEY` | Signing release artefacts |

## On-chain deployment keys are not CI secrets

Program upgrade authorities, deployer keys and multisig signers for Solana programs and EVM contracts must **never** be stored as GitHub secrets or used from CI.

- CI may build programs and contracts, run them against a local validator or node, and deploy to **devnet or testnet** with a throwaway key generated in the job.
- Mainnet deployments and upgrades are done by a maintainer from a hardware wallet or multisig, from a tagged commit, with the verifiable build recorded in the release notes.
- RPC provider keys used only for read access in CI are named `<CHAIN>_RPC_URL` (for example `SOLANA_DEVNET_RPC_URL`, `ETH_SEPOLIA_RPC_URL`).

## Rules

- Never print secrets, and never pass them to steps that run pull-request code.
- Release jobs run only on tags or published releases, never on `pull_request` or `pull_request_target`.
- Give each job the least permissions it needs; set `permissions: {}` or `contents: read` at the top of the workflow and widen per job.
- Pin third-party actions by commit SHA.
- A failed publish must fail the job. Don't hide it with `|| true` or `|| echo`.
