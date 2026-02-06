#!/bin/bash

# 変更履歴生成スクリプト
# 使用方法: ./generate-changelog.sh <file_path> <operation>
# operation: add, modify, delete

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
CHANGELOG_DIR="$PROJECT_DIR/changeLogs"

FILE_PATH="$1"
OPERATION="$2"

if [ -z "$FILE_PATH" ] || [ -z "$OPERATION" ]; then
    echo "Usage: $0 <file_path> <operation>"
    echo "  operation: add, modify, delete"
    exit 1
fi

# 対象ファイルかどうかを判定
is_target_file() {
    local path="$1"
    case "$path" in
        .claude/agents/*.md) return 0 ;;
        .claude/skills/*.md) return 0 ;;
        .claude/settings.json) return 0 ;;
        CLAUDE.md) return 0 ;;
        */CLAUDE.md) return 0 ;;
    esac
    return 1
}

# 変更種別を取得
get_change_type() {
    local path="$1"
    case "$path" in
        .claude/agents/*) echo "agent" ;;
        .claude/skills/*) echo "skill" ;;
        .claude/settings.json) echo "settings" ;;
        *CLAUDE.md) echo "claude-md" ;;
        *) echo "unknown" ;;
    esac
}

# 変更種別の表示名を取得
get_change_type_label() {
    local type="$1"
    case "$type" in
        agent) echo "Agent" ;;
        skill) echo "Skill" ;;
        settings) echo "Settings" ;;
        claude-md) echo "CLAUDE.md" ;;
        *) echo "Unknown" ;;
    esac
}

# 操作の表示名を取得
get_operation_label() {
    local op="$1"
    case "$op" in
        add) echo "追加" ;;
        modify) echo "変更" ;;
        delete) echo "削除" ;;
        *) echo "不明" ;;
    esac
}

# 相対パスに変換
get_relative_path() {
    local path="$1"
    # 絶対パスの場合、プロジェクトルートからの相対パスに変換
    if [[ "$path" == /* ]]; then
        echo "${path#$PROJECT_DIR/}"
    else
        echo "$path"
    fi
}

# メイン処理
main() {
    local rel_path
    rel_path=$(get_relative_path "$FILE_PATH")

    # 対象ファイルでなければスキップ
    if ! is_target_file "$rel_path"; then
        exit 0
    fi

    local change_type
    change_type=$(get_change_type "$rel_path")

    local change_type_label
    change_type_label=$(get_change_type_label "$change_type")

    local operation_label
    operation_label=$(get_operation_label "$OPERATION")

    # タイムスタンプを生成
    local timestamp
    timestamp=$(date +"%Y%m%d_%H%M%S")

    local datetime
    datetime=$(date +"%Y-%m-%d %H:%M:%S")

    # ログファイル名を生成
    local log_filename="${timestamp}_${change_type}_${OPERATION}.md"
    local log_path="$CHANGELOG_DIR/$log_filename"

    # changeLogsディレクトリが存在しない場合は作成
    mkdir -p "$CHANGELOG_DIR"

    # git diffを取得（modify/deleteの場合）
    local diff_content=""
    if [ "$OPERATION" = "modify" ] || [ "$OPERATION" = "delete" ]; then
        cd "$PROJECT_DIR"
        # ステージングされた差分を優先
        diff_content=$(git diff --cached "$rel_path" 2>/dev/null | head -100)
        # ステージングされていない場合は作業ディレクトリの差分
        if [ -z "$diff_content" ]; then
            diff_content=$(git diff "$rel_path" 2>/dev/null | head -100)
        fi
        # どちらもない場合はHEADの内容を表示
        if [ -z "$diff_content" ]; then
            diff_content=$(git show "HEAD:$rel_path" 2>/dev/null | head -50)
        fi
    fi

    # ファイル名を取得
    local filename
    filename=$(basename "$rel_path")

    # 変更の概要を生成
    local summary=""
    case "$change_type" in
        agent)
            summary="${filename%.md} エージェントが${operation_label}されました"
            ;;
        skill)
            summary="${filename%.md} スキルが${operation_label}されました"
            ;;
        settings)
            summary="settings.jsonが${operation_label}されました"
            ;;
        claude-md)
            summary="CLAUDE.mdが${operation_label}されました"
            ;;
    esac

    # ログファイルを生成
    {
        echo "# 変更履歴"
        echo ""
        echo "## 基本情報"
        echo ""
        echo "| 項目 | 内容 |"
        echo "|------|------|"
        echo "| 日時 | $datetime |"
        echo "| 変更種別 | $change_type_label |"
        echo "| 操作 | $operation_label |"
        echo "| 対象ファイル | \`$rel_path\` |"
        echo ""
        echo "## 変更内容"
        echo ""
        echo "### 変更の概要"
        echo ""
        echo "$summary"
        echo ""

        if [ -n "$diff_content" ]; then
            echo "### 変更差分"
            echo ""
            echo '```diff'
            echo "$diff_content"
            echo '```'
        fi
    } > "$log_path"

    echo "変更履歴を記録しました: $log_path"
}

main
