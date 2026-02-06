---
name: gogcli
description: Google各種サービス（Gmail、Calendar、Drive、Sheets、Docs、Contacts、Tasks、Chat、Classroom等）をCLIで操作するgogcliの使い方ガイド。Googleサービスを操作する際、メール送信・検索、カレンダーイベント作成、Driveファイル管理、スプレッドシート更新などを行う際に使用します。
---

# gogcli - Google Suite CLI

gogcliは、Gmail、Calendar、Drive、Docs、Sheets、Contacts、Tasks、Chat、Classroom、Keep、Groupsなど、Googleの各種サービスをコマンドラインから操作できる高速でスクリプトフレンドリーなCLIツールです。

## このスキルを使用するタイミング

- GoogleサービスをCLIから操作したい場合
- メールの検索・送信・管理を自動化したい場合
- カレンダーイベントの作成・更新・検索をしたい場合
- Google Driveのファイル管理をしたい場合
- スプレッドシートの読み書きを自動化したい場合
- 連絡先やタスクを管理したい場合
- Google Chatでメッセージを送信したい場合
- Google Classroomを管理したい場合

## インストール

### Homebrew（推奨）

```bash
brew install steipete/tap/gogcli
```

### ソースからビルド

```bash
git clone https://github.com/steipete/gogcli.git
cd gogcli
make
./bin/gog --help
```

## 初期設定

### 1. OAuth認証情報の取得

1. [Google Cloud Console](https://console.cloud.google.com/)でプロジェクト作成
2. 必要なAPI（Gmail、Calendar、Drive等）を有効化
3. OAuth 2.0クライアントID（デスクトップアプリ）を作成
4. JSONファイルをダウンロード

### 2. 認証情報の設定

```bash
# 認証情報を保存
gog auth credentials ~/Downloads/client_secret_....json

# アカウントを追加
gog auth add you@gmail.com

# テスト
export GOG_ACCOUNT=you@gmail.com
gog gmail labels list
```

### 3. アカウント選択

```bash
# 方法1: フラグで指定
gog --account you@gmail.com gmail search "test"

# 方法2: エイリアス設定
gog auth alias set work work@company.com
gog --account work gmail search "test"

# 方法3: 環境変数
export GOG_ACCOUNT=you@gmail.com
```

## サービス別コマンドリファレンス

### Gmail

#### メール検索・取得

```bash
# メール検索
gog gmail search 'from:someone@example.com subject:重要' --max 10

# スレッド取得
gog gmail thread get <threadId>

# 添付ファイル付きでダウンロード
gog gmail thread get <threadId> --download --out-dir ./attachments

# メッセージ本文を含めて検索
gog gmail messages search 'label:inbox' --max 5 --include-body
```

#### メール送信

> **⚠️ 重要: メール送信前の確認必須**
>
> メールを送信する際は、**必ずユーザーに確認を求めてから実行すること**。
> 確認なしでの`gog gmail send`コマンドの実行は**禁止**されています。
> 送信先、件名、本文の内容をユーザーに提示し、明示的な承認を得てから送信してください。

```bash
# シンプルなメール送信
gog gmail send --to recipient@example.com --subject "件名" --body "本文"

# ファイルから本文を読み込み
gog gmail send --to recipient@example.com --subject "レポート" --body-file ./report.txt

# HTML形式で送信
gog gmail send --to recipient@example.com --subject "通知" --body "プレーンテキスト" --body-html "<p>HTML本文</p>"

# 開封追跡付き
gog gmail send --to recipient@example.com --subject "Hello" --body-html "<p>Hi</p>" --track
```

#### 下書き管理

```bash
# 下書き一覧
gog gmail drafts list

# 下書き作成
gog gmail drafts create --to recipient@example.com --subject "下書き" --body "内容"

# 下書き送信（⚠️ 送信前にユーザー確認必須）
gog gmail drafts send <draftId>
```

> **⚠️ 注意**: `gog gmail drafts send`も実際にメールを送信するため、実行前に必ずユーザーの確認を得ること。

#### ラベル・フィルター

```bash
# ラベル一覧
gog gmail labels list

# ラベル作成
gog gmail labels create "マイラベル"

# フィルター作成
gog gmail filters create --from 'noreply@example.com' --add-label 'Notifications'
```

### Calendar

#### イベント表示

```bash
# 今日の予定
gog calendar events primary --today

# 今週の予定
gog calendar events primary --week

# 特定期間の予定
gog calendar events primary --from 2025-01-01 --to 2025-01-31

# イベント検索
gog calendar search "会議" --days 30

# 全カレンダーの予定
gog calendar events --all --today
```

#### イベント作成

```bash
# 基本的なイベント作成
gog calendar create primary --summary "ミーティング" \
  --from 2025-01-15T10:00:00+09:00 --to 2025-01-15T11:00:00+09:00

# 参加者・場所付き
gog calendar create primary --summary "チーム同期" \
  --from 2025-01-15T14:00:00+09:00 --to 2025-01-15T15:00:00+09:00 \
  --attendees "alice@example.com,bob@example.com" --location "Zoom"

# 繰り返しイベント（毎月）
gog calendar create primary --summary "月例支払い" \
  --from 2025-02-11T09:00:00+09:00 --to 2025-02-11T09:15:00+09:00 \
  --rrule "RRULE:FREQ=MONTHLY;BYMONTHDAY=11" \
  --reminder "email:3d" --reminder "popup:30m"

# フォーカスタイム
gog calendar focus-time --from 2025-01-15T13:00:00+09:00 --to 2025-01-15T14:00:00+09:00

# 休暇設定
gog calendar out-of-office --from 2025-01-20 --to 2025-01-21 --all-day
```

#### イベント操作

```bash
# イベント更新
gog calendar update primary <eventId> --summary "更新されたミーティング"

# 参加者追加
gog calendar update primary <eventId> --add-attendee "charlie@example.com"

# 招待への返答
gog calendar respond primary <eventId> --status accepted
gog calendar respond primary <eventId> --status declined

# イベント削除
gog calendar delete primary <eventId>
```

#### 空き時間確認

```bash
# 複数カレンダーの空き時間
gog calendar freebusy --calendars "primary,work@example.com" \
  --from 2025-01-15T00:00:00Z --to 2025-01-16T00:00:00Z

# 予定の衝突検出
gog calendar conflicts --calendars "primary,work@example.com" --today
```

### Drive

#### ファイル操作

```bash
# ファイル一覧
gog drive ls --max 20

# フォルダ内のファイル
gog drive ls --parent <folderId> --max 20

# ファイル検索
gog drive search "レポート" --max 20

# ファイルアップロード
gog drive upload ./document.pdf --parent <folderId>

# ファイルダウンロード
gog drive download <fileId> --out ./downloaded.pdf

# 形式変換してダウンロード
gog drive download <fileId> --format pdf --out ./exported.pdf
gog drive download <fileId> --format docx --out ./document.docx
```

#### フォルダ管理

```bash
# フォルダ作成
gog drive mkdir "新しいフォルダ"
gog drive mkdir "サブフォルダ" --parent <parentFolderId>

# ファイル名変更
gog drive rename <fileId> "新しい名前"

# ファイル移動
gog drive move <fileId> --parent <destinationFolderId>

# ファイル削除
gog drive delete <fileId>
```

#### 共有設定

```bash
# 権限確認
gog drive permissions <fileId>

# 共有（閲覧権限）
gog drive share <fileId> --email user@example.com --role reader

# 共有（編集権限）
gog drive share <fileId> --email user@example.com --role writer

# 共有解除
gog drive unshare <fileId> --permission-id <permissionId>
```

### Sheets（スプレッドシート）

```bash
# メタデータ取得
gog sheets metadata <spreadsheetId>

# データ読み取り
gog sheets get <spreadsheetId> 'Sheet1!A1:B10'

# データ更新（パイプ区切り）
gog sheets update <spreadsheetId> 'A1' 'val1|val2,val3|val4'

# データ更新（JSON形式）
gog sheets update <spreadsheetId> 'A1' --values-json '[["a","b"],["c","d"]]'

# データ追加
gog sheets append <spreadsheetId> 'Sheet1!A:C' 'new|row|data'

# セルクリア
gog sheets clear <spreadsheetId> 'Sheet1!A1:B10'

# 新規スプレッドシート作成
gog sheets create "新しいスプレッドシート" --sheets "Sheet1,Sheet2"

# エクスポート
gog sheets export <spreadsheetId> --format xlsx --out ./sheet.xlsx
gog sheets export <spreadsheetId> --format pdf --out ./sheet.pdf
```

### Docs（ドキュメント）

```bash
# ドキュメント情報
gog docs info <docId>

# 内容取得
gog docs cat <docId> --max-bytes 10000

# 新規作成
gog docs create "新しいドキュメント"

# コピー
gog docs copy <docId> "コピー"

# エクスポート
gog docs export <docId> --format pdf --out ./doc.pdf
gog docs export <docId> --format docx --out ./doc.docx
gog docs export <docId> --format txt --out ./doc.txt
```

### Slides（スライド）

```bash
# スライド情報
gog slides info <presentationId>

# 新規作成
gog slides create "新しいプレゼンテーション"

# エクスポート
gog slides export <presentationId> --format pdf --out ./deck.pdf
gog slides export <presentationId> --format pptx --out ./deck.pptx
```

### Contacts（連絡先）

```bash
# 連絡先一覧
gog contacts list --max 50

# 連絡先検索
gog contacts search "田中" --max 50

# 連絡先作成
gog contacts create --given-name "太郎" --family-name "山田" \
  --email "taro@example.com" --phone "+81-90-1234-5678"

# 連絡先更新
gog contacts update people/<resourceName> --email "new-email@example.com"

# Workspace組織ディレクトリ検索
gog contacts directory search "佐藤" --max 50
```

### Tasks（タスク）

```bash
# タスクリスト一覧
gog tasks lists --max 50

# タスクリスト作成
gog tasks lists create "プロジェクトA"

# タスク一覧
gog tasks list <tasklistId> --max 50

# タスク追加
gog tasks add <tasklistId> --title "レポート作成"

# 繰り返しタスク
gog tasks add <tasklistId> --title "週次ミーティング" \
  --due 2025-02-01 --repeat weekly --repeat-count 4

# タスク完了
gog tasks done <tasklistId> <taskId>

# タスク削除
gog tasks delete <tasklistId> <taskId>
```

### Chat（Google Chat）

```bash
# スペース一覧
gog chat spaces list

# スペース検索
gog chat spaces find "Engineering"

# スペース作成
gog chat spaces create "プロジェクトチャット" \
  --member alice@company.com --member bob@company.com

# メッセージ一覧
gog chat messages list spaces/<spaceId> --max 10

# メッセージ送信
gog chat messages send spaces/<spaceId> --text "ビルド完了しました！"

# DM送信
gog chat dm send user@company.com --text "確認お願いします"
```

### Classroom（教育機関向け）

```bash
# コース一覧
gog classroom courses list

# コース作成
gog classroom courses create --name "数学 101"

# 課題一覧
gog classroom coursework list <courseId>

# 課題作成
gog classroom coursework create <courseId> --title "宿題1" \
  --type ASSIGNMENT --state PUBLISHED

# 提出物の採点
gog classroom submissions grade <courseId> <courseworkId> <submissionId> --grade 85

# お知らせ投稿
gog classroom announcements create <courseId> --text "次回の授業について"
```

## 出力形式

```bash
# デフォルト: 人間が読みやすいテーブル形式
gog gmail labels list

# JSON形式（スクリプト向け）
gog gmail labels list --json

# プレーン形式（タブ区切り）
gog gmail labels list --plain
```

## 環境変数

| 変数 | 説明 |
|------|------|
| `GOG_ACCOUNT` | デフォルトアカウント |
| `GOG_CLIENT` | OAuthクライアント名 |
| `GOG_JSON` | JSON出力を有効化 |
| `GOG_PLAIN` | プレーン出力を有効化 |
| `GOG_TIMEZONE` | 出力タイムゾーン |
| `GOG_ENABLE_COMMANDS` | 許可コマンドリスト（カンマ区切り） |

## グローバルフラグ

| フラグ | 説明 |
|--------|------|
| `--account <email\|alias>` | 使用アカウント |
| `--json` | JSON出力 |
| `--plain` | プレーン出力 |
| `--out <path>` | 出力ファイルパス |
| `--verbose` | 詳細出力 |
| `--help` | ヘルプ表示 |

## ベストプラクティス

1. **最小権限の原則**: 必要なサービスのみを認証に追加

```bash
gog auth add you@gmail.com --services drive,calendar
gog auth add you@gmail.com --services drive --readonly
```

2. **エイリアスの活用**: 複数アカウントを使い分ける場合

```bash
gog auth alias set personal me@gmail.com
gog auth alias set work me@company.com
```

3. **JSON出力でスクリプト化**: 自動化にはJSON形式を使用

```bash
gog gmail search "is:unread" --json | jq '.[] | .snippet'
```

4. **コマンド制限**: エージェント使用時は許可コマンドを制限

```bash
export GOG_ENABLE_COMMANDS=calendar,tasks
```

## トラブルシューティング

**問題**: 認証エラーが発生する
**解決策**: `gog auth status`で認証状態を確認し、必要に応じて`gog auth add`で再認証

**問題**: APIクォータ超過
**解決策**: `--max`フラグで取得件数を制限し、バッチ処理を検討

**問題**: タイムゾーンがずれる
**解決策**: `GOG_TIMEZONE`環境変数または`--timezone`フラグで指定

## AIアシスタントの指示

このスキルが有効化されたとき：

1. ユーザーが操作したいGoogleサービスを特定する
2. 必要なコマンドと引数を提案する
3. 認証が必要な場合は初期設定手順を案内する
4. JSON出力が必要な場合は`--json`フラグを追加する

### 🚨 メール送信に関する絶対的ルール

**メールを送信する前に、必ずユーザーの明示的な確認を得ること。これは絶対的なルールであり、例外は認められない。**

メール送信時の必須手順：
1. 送信先（To/Cc/Bcc）を明示する
2. 件名を明示する
3. 本文の内容を明示する
4. ユーザーに「このメールを送信してよろしいですか？」と確認を求める
5. ユーザーから明示的な承認（「はい」「送信して」など）を得てから初めて実行する

**確認なしでの`gog gmail send`や`gog gmail drafts send`の実行は禁止。**

常に：
- セキュリティを考慮し、最小権限のスコープを推奨する
- 実行前にコマンドの影響を説明する
- エラー時は`--verbose`フラグでのデバッグを提案する
- **メール送信前は必ずユーザー確認を取る**

決して：
- **ユーザーの確認なしにメールを送信しない（最重要）**
- 認証情報をログに出力するコマンドを提案しない
- 大量のデータを一度に取得するコマンドを無条件で実行しない

### 🚨 ファイル操作に関する絶対的ルール
- ファイル削除は基本禁止
- ファイル、シートの値更新はユーザーの確認を必ず取る

## 追加リソース

- [gogcli GitHub](https://github.com/steipete/gogcli)
- [Google Cloud Console](https://console.cloud.google.com/)
