#!/bin/sh
# Installs the fast-spec skill. Works piped from curl (no checkout) or from a checkout.
# No sudo, no telemetry. Needs curl and tar, or git, when run without a checkout.
#
#   curl -LsSf https://raw.githubusercontent.com/ankitkpandey1/fast-spec/main/install.sh | sh
#   sh install.sh [--dir PATH | --project]
set -eu

REPO="${FAST_SPEC_REPO:-https://github.com/ankitkpandey1/fast-spec}"
dest="$HOME/.claude/skills/fast-spec"
tmp=""

usage() {
    cat <<'USAGE'
usage: sh install.sh [--dir PATH | --project] [-h]

Installs the fast-spec skill.
  --dir PATH   install into PATH (default: ~/.claude/skills/fast-spec)
  --project    install into ./.claude/skills/fast-spec
  -h, --help   show this help

Run from a checkout, it copies the local skills/fast-spec folder. Run piped from curl, it
downloads the main branch of the repository (curl and tar, or git), copies the skill, and
deletes the download. An older copy at the destination is replaced.
USAGE
}

cleanup() {
    if [ -n "$tmp" ]; then
        rm -rf "$tmp"
    fi
}
trap cleanup EXIT

while [ "$#" -gt 0 ]; do
    case "$1" in
        --dir)
            [ "$#" -ge 2 ] || { echo "error: --dir needs a path" >&2; exit 2; }
            dest="$2"
            shift 2
            ;;
        --project)
            dest="$PWD/.claude/skills/fast-spec"
            shift
            ;;
        -h|--help)
            usage
            exit 0
            ;;
        *)
            echo "error: unknown option: $1" >&2
            usage >&2
            exit 2
            ;;
    esac
done

fetch() {
    tmp=$(mktemp -d)
    if command -v curl >/dev/null 2>&1 && command -v tar >/dev/null 2>&1 \
        && curl -fsSL "$REPO/archive/refs/heads/main.tar.gz" -o "$tmp/main.tar.gz" 2>/dev/null \
        && tar -xzf "$tmp/main.tar.gz" -C "$tmp" 2>/dev/null; then
        for d in "$tmp"/*/; do
            if [ -f "${d}skills/fast-spec/SKILL.md" ]; then
                src="${d}skills/fast-spec"
                return 0
            fi
        done
    fi
    if command -v git >/dev/null 2>&1 \
        && git clone --quiet --depth 1 --branch main "$REPO.git" "$tmp/clone" 2>/dev/null; then
        src="$tmp/clone/skills/fast-spec"
        return 0
    fi
    echo "error: could not download $REPO. Need curl and tar, or git, and network access." >&2
    echo "Or copy the folder skills/fast-spec from a checkout to $dest by hand." >&2
    exit 1
}

src=""
here=""
if [ -f "$0" ]; then
    here=$(cd "$(dirname "$0")" && pwd)
fi
if [ -n "$here" ] && [ -f "$here/skills/fast-spec/SKILL.md" ]; then
    src="$here/skills/fast-spec"
else
    fetch
fi
[ -f "$src/SKILL.md" ] || { echo "error: no SKILL.md in $src" >&2; exit 1; }

# Replace an older copy, but never delete a folder that is not a fast-spec skill.
if [ -e "$dest" ]; then
    if grep -qs '^name: fast-spec$' "$dest/SKILL.md"; then
        rm -rf "$dest"
    else
        echo "error: $dest exists and is not a fast-spec skill. Choose another folder with --dir." >&2
        exit 1
    fi
fi
mkdir -p "$(dirname "$dest")"
cp -R "$src" "$dest"

echo "fast-spec installed to $dest"
echo "Start it in your agent: say \"fast-spec <your idea>\"."
echo "The lint script needs Python 3.10 or newer: python3 $dest/scripts/spec_lint.py specs/<slug>"
