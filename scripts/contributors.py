#!/usr/bin/env python3
"""Build the contributors wall for the Cryptuon org profile.

Collects everyone who has landed a commit in, opened a pull request against
(open or merged), or reported an issue on any public non-fork repository in the
org, archived ones included.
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


# Commits whose email isn't linked to a GitHub account show up as anonymous contributors.
# Map the ones we know to their GitHub login so they're credited.
EMAIL_ALIASES = {
    "abhishek@kcolbchain.com": "abhicris",
}


def is_bot(login, kind=""):
    login = (login or "").lower()
    return kind == "Bot" or login.endswith("[bot]") or login.endswith("-bot") or login in {
        "github-actions",
        "dependabot",
    }


def is_flagged(login):
    """True if GitHub hides the account from search, as it does for flagged
    (spam-restricted) users. Those accounts are left off the wall."""
    import time, urllib.error, urllib.parse
    url = "https://api.github.com/search/users?" + urllib.parse.urlencode({"q": "user:" + login})
    for attempt in range(3):
        req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
        if TOKEN:
            req.add_header("Authorization", f"Bearer {TOKEN}")
        try:
            with urllib.request.urlopen(req) as resp:
                time.sleep(2.1)  # search API: 30 requests a minute
                return json.load(resp).get("total_count", 0) == 0
        except urllib.error.HTTPError as e:
            if e.code == 422:
                time.sleep(2.1)
                return True
            if e.code in (403, 429) and attempt < 2:
                time.sleep(61)
                continue
            raise
    return False


def plural(n, word):
    return f"{n} {word}{'s' if n != 1 else ''}"


def main():
    repos = {
        r["name"]: r["archived"]
        for r in get(f"/orgs/{ORG}/repos?type=public")
        if not r["fork"]
    }
    maintainers = {m["login"] for m in get(f"/orgs/{ORG}/members")}
    people = defaultdict(lambda: {"commits": 0, "merged": 0, "open": 0, "issues": 0, "repos": set()})

    for repo in sorted(repos):
        for c in get(f"/repos/{ORG}/{repo}/contributors?anon=1"):
            login = c.get("login") or EMAIL_ALIASES.get((c.get("email") or "").lower())
            if not login or is_bot(login, c.get("type", "")) or is_bot(c.get("name")):
                continue
            people[login]["commits"] += c["contributions"]
            people[login]["repos"].add(repo)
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
            people[user["login"]][key] += 1
            people[user["login"]]["repos"].add(repo)
        for issue in get(f"/repos/{ORG}/{repo}/issues?state=all"):
            user = issue["user"]
            if "pull_request" in issue or is_bot(user["login"], user.get("type", "")):
                continue
            people[user["login"]]["issues"] += 1
            people[user["login"]]["repos"].add(repo)

    for login in [l for l in people if l not in maintainers]:
        if is_flagged(login):
            print(f"{login}: hidden by GitHub (flagged), left off the wall")
            del people[login]

    def summary(login):
        p = people[login]
        bits = [
            plural(p["merged"], "merged PR") if p["merged"] else "",
            plural(p["open"], "open PR") if p["open"] else "",
            plural(p["commits"], "commit") if p["commits"] else "",
            plural(p["issues"], "issue") if p["issues"] else "",
        ]
        return f"{login}: {', '.join(b for b in bits if b)} in {', '.join(sorted(p['repos']))}"

    def tile(login, size):
        return (
            f'<a href="https://github.com/{login}" title="{summary(login)}">'
            f'<img src="https://github.com/{login}.png?size={size * 2}" width="{size}" height="{size}" alt="{login}"></a>'
        )

    def rank(login):
        p = people[login]
        return (-(p["merged"] * 10 + p["open"] * 3 + p["commits"] + p["issues"] * 2), login.lower())

    def codes(login):
        p = people[login]
        return p["commits"] or p["merged"] or p["open"]

    builders = sorted((l for l in people if l not in maintainers and codes(l)), key=rank)
    reporters = sorted((l for l in people if l not in maintainers and not codes(l)), key=rank)
    core = sorted((l for l in people if l in maintainers), key=rank)

    lines = [START]
    if builders:
        lines.append("<p>" + " ".join(tile(l, 56) for l in builders) + "</p>")
    else:
        lines.append("<p><i>Your avatar goes here.</i> Pick an issue from the roadmap and open a pull request.</p>")
    if reporters:
        lines.append("<p><sub>Thanks also to everyone who reported issues:</sub><br>" + " ".join(tile(l, 32) for l in reporters) + "</p>")
    lines.append(
        f"<sub>{plural(len(builders), 'code contributor')} and {plural(len(reporters), 'issue reporter')} across "
        f"{len(repos)} repositories · maintained by {' '.join(tile(l, 20) for l in core)} · "
        '<a href="https://github.com/cryptuon/.github/blob/main/CONTRIBUTORS.md">full list</a> · updated weekly · '
        "four merged PRs earn an invitation to the contributors team</sub>"
    )
    lines.append(END)
    block = "\n".join(lines)

    text = README.read_text()
    if START not in text or END not in text:
        sys.exit(f"markers missing from {README}")
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    README.write_text(head + block + tail)

    def repo_links(login):
        return ", ".join(
            f"[{r}](https://github.com/{ORG}/{r})" + (" (archived)" if repos.get(r) else "")
            for r in sorted(people[login]["repos"])
        )

    def row(login, role=""):
        p = people[login]
        return (
            f'| <img src="https://github.com/{login}.png?size=48" width="24" height="24" alt=""> '
            f"| [{login}](https://github.com/{login}){role} | {p['merged']} | {p['open']} | {p['commits']} | {p['issues']} | {repo_links(login)} |"
        )

    header = [
        "| | contributor | merged PRs | open PRs | commits | issues | repositories |",
        "|---|---|---|---|---|---|---|",
    ]
    out = [
        "# Contributors",
        "",
        "Everyone who has landed a commit in, opened a pull request against, or reported an issue on a public "
        "Cryptuon Research repository, including archived ones. Generated weekly by `scripts/contributors.py`; "
        "don't edit by hand.",
        "",
        "Want to be on this list? Pick an issue from the [roadmap board](https://github.com/orgs/cryptuon/projects/1) "
        "and read [CONTRIBUTING.md](CONTRIBUTING.md). After **four merged pull requests** you're invited to the "
        "`contributors` team, with triage access across the public repositories.",
        "",
        "## Code contributors",
        "",
        *header,
        *(row(l) for l in builders),
    ]
    if reporters:
        out += ["", "## Issue reporters", "", *header, *(row(l) for l in reporters)]
    out += ["", "## Maintainers", "", *header, *(row(l, " (maintainer)") for l in core)]
    (ROOT / "CONTRIBUTORS.md").write_text("\n".join(out) + "\n")
    print(f"{len(builders)} code contributors, {len(reporters)} issue reporters, {len(core)} maintainers, {len(repos)} repos")


if __name__ == "__main__":
    main()
