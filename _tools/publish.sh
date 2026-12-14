#!/usr/bin/env bash
# Publish one project's rendered documentation into this repository.
#
#   _tools/publish.sh <project> <site directory> [<what is being published>]
#
# Run from a project's CI, out of a clone of this repository made with that
# project's deploy key. Replaces the folder <project>/ with the contents of
# the site directory, rewrites index.html and pushes to main. Other projects
# push here too: when the push is refused because main moved, the change is
# made again on top of the new main and pushed again.
set -euo pipefail

main() {
  local project="${1:?usage: publish.sh <project> <site directory> [<label>]}"
  local site="${2:?usage: publish.sh <project> <site directory> [<label>]}"
  local label="${3:-}"
  local here; here="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

  # a folder name, and none of this repository's own
  if ! [[ "$project" =~ ^[A-Za-z0-9][A-Za-z0-9.-]*$ ]]; then
    echo "publish: '$project' is not a project name (letters, digits, '.', '-')" >&2; exit 2
  fi
  site="$(cd "$site" && pwd)"
  if [ ! -f "$site/index.html" ]; then
    echo "publish: $site has no index.html" >&2; exit 2
  fi

  cd "$here"
  git config user.name  "github-actions[bot]"
  git config user.email "41898282+github-actions[bot]@users.noreply.github.com"

  local attempt
  for attempt in 1 2 3 4 5 6; do
    git fetch --quiet --depth 1 origin main
    git reset --quiet --hard FETCH_HEAD
    git clean --quiet -fdx
    rm -rf -- "./$project"
    mkdir -- "./$project"
    cp -a "$site/." "./$project/"
    python3 _tools/index.py
    git add -A
    if git diff --cached --quiet; then
      echo "publish: $project is already up to date"; return 0
    fi
    git commit --quiet -m "$project: publish${label:+ $label}"
    if git push --quiet origin HEAD:main; then
      echo "publish: $project published (try $attempt)"; return 0
    fi
    echo "publish: main moved, trying again ($attempt)" >&2
    sleep $((attempt * 3 + RANDOM % 5))
  done
  echo "publish: could not push after 6 tries" >&2; exit 1
}

# the whole script is read before it runs: a reset may replace this file
main "$@"; exit
