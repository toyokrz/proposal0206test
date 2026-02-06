#!/bin/bash

# Claude Code PostToolUse Hook
# Write/Editツールの実行後に変更履歴を生成します
#
# 入力（stdin）: JSON形式
# {
#   "tool_name": "Write" | "Edit",
#   "tool_input": { "file_path": "..." }
# }

set -e

# プロジェクトルートを取得
if [ -n "$CLAUDE_PROJECT_DIR" ]; then
    PROJECT_DIR="$CLAUDE_PROJECT_DIR"
else
    SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
    PROJECT_DIR="$(cd "$SCRIPT_DIR/../.." && pwd)"
fi

GENERATE_SCRIPT="$PROJECT_DIR/scripts/generate-changelog.sh"

# generate-changelog.shが存在しない場合はスキップ
if [ ! -f "$GENERATE_SCRIPT" ]; then
    exit 0
fi

# stdinからJSONを読み取り
input=$(cat)

# jqがインストールされていない場合は簡易パース
if command -v jq &> /dev/null; then
    tool_name=$(echo "$input" | jq -r '.tool_name // empty')
    file_path=$(echo "$input" | jq -r '.tool_input.file_path // empty')
else
    # jqがない場合は簡易的なパース（信頼性は低い）
    tool_name=$(echo "$input" | grep -o '"tool_name"[[:space:]]*:[[:space:]]*"[^"]*"' | sed 's/.*: *"\([^"]*\)".*/\1/')
    file_path=$(echo "$input" | grep -o '"file_path"[[:space:]]*:[[:space:]]*"[^"]*"' | sed 's/.*: *"\([^"]*\)".*/\1/')
fi

# Write/Editツール以外はスキップ
if [ "$tool_name" != "Write" ] && [ "$tool_name" != "Edit" ]; then
    exit 0
fi

# file_pathが空の場合はスキップ
if [ -z "$file_path" ]; then
    exit 0
fi

# 相対パスに変換
if [[ "$file_path" == /* ]]; then
    rel_path="${file_path#$PROJECT_DIR/}"
else
    rel_path="$file_path"
fi

# 対象ファイルパターンをチェック
is_target=false
case "$rel_path" in
    .claude/agents/*.md) is_target=true ;;
    .claude/skills/*.md) is_target=true ;;
    .claude/settings.json) is_target=true ;;
    CLAUDE.md) is_target=true ;;
esac

if [ "$is_target" = false ]; then
    exit 0
fi

# 操作を判定（ファイルの存在確認で判定）
if [ -f "$PROJECT_DIR/$rel_path" ]; then
    # ファイルが存在する場合
    # git statusで追跡状態を確認
    cd "$PROJECT_DIR"
    if git ls-files --error-unmatch "$rel_path" &>/dev/null; then
        operation="modify"
    else
        operation="add"
    fi
else
    operation="delete"
fi

# 変更履歴を生成
"$GENERATE_SCRIPT" "$rel_path" "$operation" 2>/dev/null || true
