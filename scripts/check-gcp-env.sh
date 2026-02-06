#!/bin/bash

# GCP環境変数チェックスクリプト
# /gemini-ppt スキル用

set -e

ENV_FILE="config/.env"
ENV_EXAMPLE="templates/.env.example"

# 色定義
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo "=== GCP環境変数チェック ==="

# config/.envファイルの存在チェック
if [ ! -f "$ENV_FILE" ]; then
    echo -e "${RED}[ERROR] config/.env ファイルが存在しません${NC}"
    echo ""
    echo "以下の手順で設定してください:"
    echo "1. templates/.env.example を config/.env にコピー"
    echo "2. config/.env を編集してGCP設定を追加"
    echo ""
    echo "コマンド例:"
    echo "  cp templates/.env.example config/.env"
    echo "  # config/.envを編集してGCP設定を追加"
    exit 1
fi

# .envファイルを読み込む
if [ -f "$ENV_FILE" ]; then
    export $(grep -v '^#' "$ENV_FILE" | grep -v '^$' | xargs)
fi

# 必須環境変数のチェック
MISSING_VARS=()

if [ -z "$GOOGLE_CLOUD_PROJECT" ] || [ "$GOOGLE_CLOUD_PROJECT" = "your-gcp-project-id" ]; then
    MISSING_VARS+=("GOOGLE_CLOUD_PROJECT")
fi

if [ -z "$GOOGLE_APPLICATION_CREDENTIALS" ] || [ "$GOOGLE_APPLICATION_CREDENTIALS" = "/path/to/your/service-account-key.json" ]; then
    MISSING_VARS+=("GOOGLE_APPLICATION_CREDENTIALS")
fi

# 結果の表示
if [ ${#MISSING_VARS[@]} -eq 0 ]; then
    echo -e "${GREEN}[OK] GCP環境変数が正しく設定されています${NC}"
    echo ""
    echo "GOOGLE_CLOUD_PROJECT: $GOOGLE_CLOUD_PROJECT"
    echo "GOOGLE_APPLICATION_CREDENTIALS: $GOOGLE_APPLICATION_CREDENTIALS"

    # 認証ファイルの存在チェック
    if [ ! -f "$GOOGLE_APPLICATION_CREDENTIALS" ]; then
        echo -e "${YELLOW}[WARNING] 認証ファイルが見つかりません: $GOOGLE_APPLICATION_CREDENTIALS${NC}"
        exit 1
    else
        echo -e "${GREEN}[OK] 認証ファイルが存在します${NC}"
    fi

    exit 0
else
    echo -e "${RED}[ERROR] 以下の環境変数が未設定です:${NC}"
    for var in "${MISSING_VARS[@]}"; do
        echo "  - $var"
    done
    echo ""
    echo "config/.env ファイルを編集して、以下の情報を設定してください:"
    echo ""
    echo "GOOGLE_CLOUD_PROJECT=あなたのGCPプロジェクトID"
    echo "GOOGLE_APPLICATION_CREDENTIALS=/path/to/your/service-account-key.json"
    exit 1
fi
