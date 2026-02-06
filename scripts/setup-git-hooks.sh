#!/bin/bash

# git hooks セットアップスクリプト
# post-commitフックを.git/hooks/にコピーします

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
GIT_HOOKS_DIR="$PROJECT_DIR/.git/hooks"
SOURCE_HOOK="$SCRIPT_DIR/hooks/post-commit"

echo "=== Git Hooks セットアップ ==="
echo ""

# .git/hooksディレクトリの存在確認
if [ ! -d "$GIT_HOOKS_DIR" ]; then
    echo "エラー: .git/hooksディレクトリが見つかりません"
    echo "このスクリプトはgitリポジトリのルートから実行してください"
    exit 1
fi

# ソースフックの存在確認
if [ ! -f "$SOURCE_HOOK" ]; then
    echo "エラー: $SOURCE_HOOK が見つかりません"
    exit 1
fi

# 既存のpost-commitフックがある場合はバックアップ
if [ -f "$GIT_HOOKS_DIR/post-commit" ]; then
    backup_file="$GIT_HOOKS_DIR/post-commit.backup.$(date +%Y%m%d_%H%M%S)"
    echo "既存のpost-commitフックをバックアップします: $backup_file"
    cp "$GIT_HOOKS_DIR/post-commit" "$backup_file"
fi

# post-commitフックをコピー
echo "post-commitフックをインストールしています..."
cp "$SOURCE_HOOK" "$GIT_HOOKS_DIR/post-commit"
chmod +x "$GIT_HOOKS_DIR/post-commit"

# generate-changelog.shに実行権限を付与
echo "generate-changelog.shに実行権限を付与しています..."
chmod +x "$SCRIPT_DIR/generate-changelog.sh"

echo ""
echo "=== セットアップ完了 ==="
echo ""
echo "以下のファイルがインストールされました:"
echo "  - $GIT_HOOKS_DIR/post-commit"
echo ""
echo "対象ファイルをコミットすると、changeLogs/に変更履歴が自動記録されます。"
echo ""
echo "対象ファイル:"
echo "  - .claude/agents/*.md"
echo "  - .claude/skills/*.md"
echo "  - .claude/settings.json"
echo "  - CLAUDE.md"
