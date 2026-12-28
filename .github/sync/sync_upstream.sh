#!/usr/bin/env bash
# Mirror moesnow/March7thAssistant into this repo, keeping the Vietnamese files on top.
# Run from the repo root. Needs: git, tar, python3 with polib. Stages the result; does not commit.
set -euo pipefail

UPSTREAM="${UPSTREAM:-https://github.com/moesnow/March7thAssistant.git}"
REF="${UPSTREAM_REF:-main}"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

# Paths that belong to this repo only; everything else mirrors upstream.
# .github/workflows is local because Actions' GITHUB_TOKEN may not push workflow changes.
is_local() {
  case "$1" in
    .github/workflows/*|.github/sync/*|.github/README.md|.github/CONTRIBUTING.md|.github/CHANGELOG_VIETHOA.md|.github/CHUC_NANG.md|VIETHOA.md|assets/screenshot/*_vi_VN.png|assets/locales/vi_VN/*|assets/docs/*_vi_VN.md|Android/app/src/main/res/values-vi/*|Android/app/src/main/python/android_vi_logs.py|utils/vi_logs.py|module/vi_channel_tutorials.py|Android/app/src/main/kotlin/top/m7a/ViAppLog.kt|Android/app/src/main/kotlin/top/m7a/ViGameNames.kt|Android/app/src/main/kotlin/top/m7a/ViLanguage.kt|Android/app/src/main/kotlin/top/m7a/ui/ViLanguageRow.kt|Android/app/src/main/kotlin/top/m7a/ui/ViUpdateNotes.kt) return 0 ;;
    *) return 1 ;;
  esac
}

git clone -q --depth 1 --branch "$REF" "$UPSTREAM" "$WORK/up"
UP="$WORK/up"
COMMIT="$(git -C "$UP" rev-parse HEAD)"

# Drop files upstream no longer has (local files stay), then copy upstream's files over.
git ls-files -z | while IFS= read -r -d '' f; do
  is_local "$f" || [ -n "$(git -C "$UP" ls-files -- "$f")" ] || git rm -q --ignore-unmatch -- "$f"
done
git -C "$UP" ls-files -s | awk '$1!="160000"{sub(/^[^\t]*\t/,""); print}' | while IFS= read -r f; do
  is_local "$f" || printf '%s\0' "$f"
done | tar -C "$UP" --null -T - -cf - | tar -xf -

python3 .github/sync/add_vi_vn.py .
python3 .github/sync/patch_android_vi.py .
echo "$COMMIT" > .github/sync/UPSTREAM_COMMIT
git add -A

# Submodules stay as links at upstream's commits (add -A drops them when their folder is empty).
git -C "$UP" ls-files -s | awk '$1=="160000"{print $2, $4}' | while read -r sha path; do
  mkdir -p "$path"
  git update-index --add --cacheinfo "160000,$sha,$path"
done
echo "upstream=$COMMIT"
