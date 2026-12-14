#!/usr/bin/env python3
"""Build the contributors wall for the Cryptuon org profile.

Collects everyone who has landed a commit in, or opened a pull request against
(open or merged), any public, non-archived, non-fork repository in the org.
Writes CONTRIBUTORS.md and rewrites the block between the contributors markers
in profile/README.md. Standard library only; needs GITHUB_TOKEN (or GH_TOKEN).
"""
import json
import os
import sys
import urllib.request
from collections import defaultdict
from pathlib import Path

ORG = "cryptuon"
ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "profile" / "README.md"
START, END = "<!-- contributors:start -->", "<!-- contributors:end -->"
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")


def get(path):
    """GET every page of a GitHub REST endpoint and return the combined list."""
    url = f"https://api.github.com{path}{'&' if '?' in path else '?'}per_page=100"
    out = []
    while url:
        req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
        if TOKEN:
            req.add_header("Authorization", f"Bearer {TOKEN}")
        with urllib.request.urlopen(req) as resp:
            if resp.status == 204:
                return out
            out.extend(json.load(resp))
            url = None
            for part in resp.headers.get("Link", "").split(","):
                if 'rel="next"' in part:
                    url = part[part.index("<") + 1 : part.index(">")]
    return out


def is_bot(login, kind):
    return kind == "Bot" or login.endswith("[bot]") or login in {"github-actions", "dependabot"}


def main():
    repos = [
        r["name"]
        for r in get(f"/orgs/{ORG}/repos?type=public")
        if not r["archived"] and not r["fork"]
    ]
    maintainers = {m["login"] for m in get(f"/orgs/{ORG}/members")}
    people = defaultdict(lambda: {"commits": 0, "merged": 0, "open": 0, "repos": set()})

    for repo in sorted(repos):
        for c in get(f"/repos/{ORG}/{repo}/contributors"):
            if is_bot(c["login"], c.get("type", "")):
                continue
            p = people[c["login"]]
            p["commits"] += c["contributions"]
            p["repos"].add(repo)
        for pr in get(f"/repos/{ORG}/{repo}/pulls?state=all"):
            user = pr["user"]
            if is_bot(user["login"], user.get("type", "")):
                continue
            if pr.get("merged_at"):
                key = "merged"
            elif pr["state"] == "open":
                key = "open"
            else:
                continue
            p = people[user["login"]]
            p[key] += 1
            p["repos"].add(repo)

    def tile(login, size):
        p = people[login]
        bits = []
        if p["merged"]:
            bits.append(f"{p['merged']} merged PR{'s' if p['merged'] != 1 else ''}")
        if p["open"]:
            bits.append(f"{p['open']} open PR{'s' if p['open'] != 1 else ''}")
        if p["commits"]:
            bits.append(f"{p['commits']} commit{'s' if p['commits'] != 1 else ''}")
        title = f"{login}: {', '.join(bits)} in {', '.join(sorted(p['repos']))}"
        return (
            f'<a href="https://github.com/{login}" title="{title}">'
            f'<img src="https://github.com/{login}.png?size={size * 2}" width="{size}" height="{size}" alt="{login}"></a>'
        )

    def rank(login):
        p = people[login]
        return (-(p["merged"] * 10 + p["open"] * 3 + p["commits"]), login.lower())
    community = sorted((l for l in people if l not in maintainers), key=rank)
    core = sorted((l for l in people if l in maintainers), key=rank)

    wall = []
    if community:
        wall.append(" ".join(tile(l, 56) for l in community))
    else:
        wall.append("<i>Your avatar goes here.</i> Pick an issue from the roadmap and open a pull request.")
    block = "\n".join(
        [
            START,
            f"<p>{wall[0]}</p>",
            f"<sub>{len(community)} community contributor{'s' if len(community) != 1 else ''} across "
            f"{len(repos)} repositories · maintained by {' '.join(tile(l, 20) for l in core)} · "
            '<a href="https://github.com/cryptuon/.github/blob/main/CONTRIBUTORS.md">full list</a> · updated weekly · '
            "two merged PRs earn an invitation to the contributors team</sub>",
            END,
        ]
    )

    text = README.read_text()
    if START not in text or END not in text:
        sys.exit(f"markers missing from {README}")
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    README.write_text(head + block + tail)

    lines = [
        "# Contributors",
        "",
        "Everyone who has landed a commit in, or opened a pull request against, a public Cryptuon Research repository. "
        "Generated weekly by `scripts/contributors.py`; don't edit by hand.",
        "",
        "Want to be on this list? Pick an issue from the [roadmap board](https://github.com/orgs/cryptuon/projects/1) "
        "and read [CONTRIBUTING.md](CONTRIBUTING.md). After **two merged pull requests** you're invited to the "
        "`contributors` team, with triage access across the public repositories.",
        "",
        "| | contributor | merged PRs | open PRs | commits | repositories |",
        "|---|---|---|---|---|---|",
    ]
    for login in community + core:
        p = people[login]
        role = " (maintainer)" if login in maintainers else ""
        repo_links = ", ".join(f"[{r}](https://github.com/{ORG}/{r})" for r in sorted(p["repos"]))
        lines.append(
            f'| <img src="https://github.com/{login}.png?size=48" width="24" height="24" alt=""> '
            f"| [{login}](https://github.com/{login}){role} | {p['merged']} | {p['open']} | {p['commits']} | {repo_links} |"
        )
    (ROOT / "CONTRIBUTORS.md").write_text("\n".join(lines) + "\n")
    print(f"{len(community)} community, {len(core)} maintainers, {len(repos)} repos")


if __name__ == "__main__":
    main()
