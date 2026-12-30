#!/usr/bin/env python3
"""Hitung progress GitHub Project dan tulis ke blok PROJECT_PROGRESS di README.md.

Butuh GitHub CLI (gh) dan variabel GH_TOKEN, PROJECT_OWNER, PROJECT_NUMBER.
"""
import os
import re
import subprocess
from pathlib import Path

DONE = {"done", "selesai", "completed", "complete"}
README = Path(__file__).resolve().parent.parent / "README.md"
BLOCK = re.compile(r"<!-- PROJECT_PROGRESS:START -->.*?<!-- PROJECT_PROGRESS:END -->", re.S)

# Item yang diarsipkan ikut dihitung, supaya progress tidak turun saat kartu Done diarsipkan.
QUERY = """
query($owner: String!, $number: Int!, $endCursor: String) {
  repositoryOwner(login: $owner) {
    ... on ProjectV2Owner {
      projectV2(number: $number) {
        items(first: 100, after: $endCursor, archivedStates: [ARCHIVED, NOT_ARCHIVED]) {
          pageInfo { hasNextPage endCursor }
          nodes {
            fieldValueByName(name: "Status") {
              ... on ProjectV2ItemFieldSingleSelectValue { name }
            }
          }
        }
      }
    }
  }
}
"""


def fetch_statuses(owner, number):
    result = subprocess.run(
        ["gh", "api", "graphql", "--paginate", "-f", f"query={QUERY}",
         "-f", f"owner={owner}", "-F", f"number={number}",
         "--jq", ".data.repositoryOwner.projectV2.items.nodes[].fieldValueByName.name // empty"],
        stdout=subprocess.PIPE, encoding="utf-8", check=True)
    return result.stdout.splitlines()


def render(statuses):
    total = len(statuses)
    done = sum(s.strip().lower() in DONE for s in statuses)
    percent = done * 100 // total if total else 0
    return (
        "<!-- PROJECT_PROGRESS:START -->\n"
        f"![Progress](https://geps.dev/progress/{percent})\n\n"
        f"**Progress Kanban:** {done}/{total} item selesai ({percent}%).\n"
        "<!-- PROJECT_PROGRESS:END -->"
    )


def update(text, statuses):
    new, count = BLOCK.subn(render(statuses), text, count=1)
    if not count:
        raise SystemExit("Penanda PROJECT_PROGRESS tidak ditemukan di README.md")
    return new


if __name__ == "__main__":
    statuses = fetch_statuses(os.environ["PROJECT_OWNER"], os.environ["PROJECT_NUMBER"])
    README.write_text(update(README.read_text(encoding="utf-8"), statuses), encoding="utf-8")
    print(render(statuses))
