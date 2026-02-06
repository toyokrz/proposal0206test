# gogcli セットアップガイド

参考: https://zenn.dev/takna/articles/gog-cli-setup-guide

---

## 1. gogcliとは

gogcli は AIエージェントが Google Workspace サービスを操作できる CLI ツールです。

**対応サービス:**
- Gmail（メール検索・送信）
- Google Calendar（予定確認・作成）
- Google Drive（ファイル管理）
- Google Sheets（スプレッドシート操作）
- Google Docs, Contacts, Tasks, Chat, Classroom 等

---

## 2. インストール方法

### macOS（Homebrew）

```bash
brew install gogcli
```

### その他のOS

公式サイトを参照: https://gogcli.sh/

---

## 3. Google Cloud Project 設定

### 3.1 プロジェクト作成

1. [Google Cloud Console](https://console.cloud.google.com/) にアクセス
2. 画面上部のプロジェクト選択メニューをクリック
3. 「新しいプロジェクト」を選択
4. プロジェクト名を入力（例: `gog-cli`）
5. 「作成」をクリック

### 3.2 必要APIの有効化

「APIとサービス」→「ライブラリ」から以下のAPIを検索して有効化:

| API | 用途 |
|-----|------|
| Gmail API | メール操作 |
| Google Calendar API | カレンダー操作 |
| Google Drive API | ファイル管理 |
| Google Sheets API | スプレッドシート操作 |

---

## 4. OAuth認証設定

### 4.1 OAuth同意画面の設定

1. 「APIとサービス」→「OAuth 同意画面」へ移動
2. User Type: **「外部(External)」** を選択
3. アプリ情報を入力:
   - アプリ名: `gog-cli`（任意）
   - ユーザーサポートメール: 自分のメールアドレス
   - デベロッパーの連絡先: 自分のメールアドレス
4. 「保存して次へ」をクリック
5. スコープ設定はスキップ（後で自動設定される）
6. **「対象(Audience)」セクション** で自分のGoogleアカウントをテストユーザーに追加

### 4.2 OAuthクライアントIDの作成

1. 「APIとサービス」→「認証情報」へ移動
2. 「認証情報を作成」→「OAuth クライアント ID」を選択
3. アプリケーションの種類: **「デスクトップ アプリ」**
4. 名前を入力（例: `gog-cli-desktop`）
5. 「作成」をクリック
6. **JSONファイルをダウンロード**

---

## 5. 初期設定コマンド

### 5.1 認証情報ファイルの配置

```bash
# 設定ディレクトリ作成
mkdir -p ~/.config/gog

# JSONファイルを移動（ファイル名は実際のものに置き換え）
mv ~/Downloads/client_secret_*.json ~/.config/gog/credentials.json

# パーミッション設定（セキュリティのため）
chmod 600 ~/.config/gog/credentials.json
```

### 5.2 gogcli への認証情報登録

```bash
# クライアント情報を登録
gog auth credentials ~/.config/gog/credentials.json

# アカウントでログイン（ブラウザが起動）
gog auth add your-email@gmail.com
```

**ブラウザ認証時の注意:**
- 素早く操作してください（タイムアウトあり）
- タイムアウト時は再度コマンドを実行
- 「このアプリは確認されていません」警告が出たら「続行」をクリック
- macOS環境ではキーチェーンへのアクセス許可が必要

### 5.3 環境変数の設定

`.zshrc` または `.bashrc` に追記:

```bash
export GOG_ACCOUNT=your-email@gmail.com
```

設定を反映:

```bash
source ~/.zshrc  # または source ~/.bashrc
```

### 5.4 動作確認

```bash
# Gmailのラベル一覧を取得
gog gmail labels list

# Driveのファイル一覧を取得
gog drive list --limit 5
```

---

## 6. 基本的な使い方

### Gmail

```bash
# 未読メールを検索
gog gmail search "is:unread" --limit 10

# 特定の送信者からのメール検索
gog gmail search "from:example@gmail.com"

# メール送信
gog gmail send --to "recipient@example.com" --subject "件名" --body "本文"
```

### Calendar

```bash
# 今日の予定を確認
gog calendar events --today

# 今週の予定を確認
gog calendar events --week

# 予定を作成
gog calendar create "ミーティング" --start "2026-02-03T10:00:00" --end "2026-02-03T11:00:00"
```

### Drive

```bash
# ファイル一覧
gog drive list --limit 10

# ファイル検索
gog drive search "name contains '報告書'"

# フォルダ内のファイル一覧
gog drive list --folder "フォルダID"
```

### Sheets

```bash
# スプレッドシートの内容を取得
gog sheets get "スプレッドシートID" --range "Sheet1!A1:D10"

# データを書き込み
gog sheets update "スプレッドシートID" --range "Sheet1!A1" --values "値1,値2,値3"
```

---

## 7. 注意点・Tips

### コマンド構文の違い

サービスごとにコマンド構文が異なるので注意:

| サービス | コマンド例 | 備考 |
|---------|-----------|------|
| Drive | `gog drive list` | `list` が必須 |
| Calendar | `gog calendar events` | `list` は不要 |
| Gmail | `gog gmail labels list` | サブコマンドによる |

### AI活用時のTips

- `--json` オプションで機械可読な出力を取得可能
- Claude Codeで使用時は「gog スキルを使って」と指示すると確実に実行される

### Mac固有の設定

- 初回認証時にキーチェーンへのアクセス許可ダイアログが表示される
- 「許可」を選択しないと認証情報が保存されない

### トラブルシューティング

| 問題 | 対処法 |
|------|--------|
| 認証タイムアウト | `gog auth add` を再実行 |
| APIエラー | Google Cloud ConsoleでAPIが有効化されているか確認 |
| 権限エラー | テストユーザーに自分のアカウントが追加されているか確認 |

---

## 参考リンク

- 公式サイト: https://gogcli.sh/
- Zenn記事: https://zenn.dev/takna/articles/gog-cli-setup-guide
