#!/usr/bin/env python3
"""Regenerate the public repository index in profile/README.md.

Lists the non-fork, non-archived public repositories of the Avunu
organization, ranked by commits on their default branch over the last
WINDOW_DAYS days, and rewrites the block between the repo-index markers.
Descriptions come from GitHub. A repository with a blank GitHub description
falls back to scripts/repo-descriptions.json.

Standard library only. Needs GITHUB_TOKEN (or GH_TOKEN) in the environment.
"""

import datetime as dt
import json
import os
import pathlib
import re
import sys
import urllib.request

ORG = "Avunu"
WINDOW_DAYS = 90
TOP_N = 25
API = "https://api.github.com"

ROOT = pathlib.Path(__file__).resolve().parent.parent
README = ROOT / "profile" / "README.md"
DESCRIPTIONS = ROOT / "scripts" / "repo-descriptions.json"
START = "<!-- repo-index:start -->"
END = "<!-- repo-index:end -->"
WORKFLOW_URL = f"https://github.com/{ORG}/.github/blob/main/.github/workflows/update-repo-index.yml"


def call(url, token, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    method = "GET" if payload is None else "POST"
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", f"Bearer {token}")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "avunu-repo-index")
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp)


def public_repos(token):
    repos, page = [], 1
    while True:
        batch = call(f"{API}/orgs/{ORG}/repos?type=public&per_page=100&page={page}", token)
        repos.extend(batch)
        if len(batch) < 100:
            return repos
        page += 1


def commits_since(names, token, since):
    """Commits on each repository's default branch since `since`, keyed by name."""
    counts = {}
    for start in range(0, len(names), 20):
        chunk = names[start:start + 20]
        fields = " ".join(
            f'r{i}: repository(owner: "{ORG}", name: "{name}") {{'
            f' defaultBranchRef {{ target {{ ... on Commit {{'
            f' history(since: "{since}") {{ totalCount }} }} }} }} }}'
            for i, name in enumerate(chunk)
        )
        result = call(f"{API}/graphql", token, {"query": "query { " + fields + " }"})
        data = result.get("data") or {}
        for i, name in enumerate(chunk):
            node = data.get(f"r{i}") or {}
            target = (node.get("defaultBranchRef") or {}).get("target") or {}
            counts[name] = (target.get("history") or {}).get("totalCount", 0)
    return counts


def cell(text):
    """Make text safe for one Markdown table cell."""
    return " ".join((text or "").split()).replace("|", "\\|")


def main():
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        sys.exit("GITHUB_TOKEN or GH_TOKEN must be set")

    now = dt.datetime.now(dt.timezone.utc)
    since = (now - dt.timedelta(days=WINDOW_DAYS)).strftime("%Y-%m-%dT%H:%M:%SZ")
    repos = [r for r in public_repos(token) if not r["fork"] and not r["archived"]]
    counts = commits_since([r["name"] for r in repos], token, since)

    ranked = sorted(
        (r for r in repos if counts.get(r["name"], 0) > 0),
        key=lambda r: (-counts[r["name"]], r["name"].lower()),
    )[:TOP_N]
    if len(ranked) < TOP_N:
        sys.exit(f"only {len(ranked)} active repositories found; not replacing the index")

    overrides = json.loads(DESCRIPTIONS.read_text(encoding="utf-8"))
    lines = [
        f"Ranked by commits to the default branch in the last {WINDOW_DAYS} days, to {now:%Y-%m-%d} UTC. "
        "Archived repositories and forks are left out, so upstream history in forks such as `frappe` "
        "does not inflate the ranking. Commit counts include bot commits. "
        f"Regenerated weekly by [`update-repo-index.yml`]({WORKFLOW_URL}); do not edit the table by hand.",
        "",
        f"| # | Repository | Commits ({WINDOW_DAYS} days) | Description |",
        "| --- | --- | --- | --- |",
    ]
    for rank, repo in enumerate(ranked, 1):
        name = repo["name"]
        description = repo.get("description") or overrides.get(name, "")
        lines.append(
            f"| {rank} | [`{name}`]({repo['html_url']}) | {counts[name]} | {cell(description) or '—'} |"
        )
    lines += ["", f"All public repositories: https://github.com/orgs/{ORG}/repositories"]
    section = "\n".join(lines)

    text = README.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.DOTALL)
    if not pattern.search(text):
        sys.exit(f"{README} has no {START} ... {END} block")
    updated = pattern.sub(lambda _: f"{START}\n{section}\n{END}", text, count=1)
    README.write_text(updated, encoding="utf-8")
    print(f"Wrote {len(ranked)} rows to {README}")


if __name__ == "__main__":
    main()
