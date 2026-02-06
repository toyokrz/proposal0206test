# gogcli 詳細コマンドリファレンス

## 認証コマンド詳細

### OAuth認証情報管理

```bash
# 認証情報を保存
gog auth credentials ~/Downloads/client_secret_xxx.json

# 認証情報一覧
gog auth credentials list

# 別クライアント用の認証情報
gog --client work auth credentials ~/work-credentials.json
```

### アカウント管理

```bash
# アカウント追加（全サービス）
gog auth add you@gmail.com

# 特定サービスのみ
gog auth add you@gmail.com --services drive,calendar

# 読み取り専用
gog auth add you@gmail.com --services drive --readonly

# Driveスコープ指定
gog auth add you@gmail.com --services drive --drive-scope readonly
# スコープ: full (デフォルト), readonly, file (制限付き書き込み)

# アカウント削除
gog auth remove you@gmail.com

# 認証状態確認
gog auth status

# 認証トークン確認
gog auth tokens

# アカウント一覧
gog auth list
gog auth list --check  # トークン有効性チェック付き
```

### エイリアス管理

```bash
# エイリアス設定
gog auth alias set work work@company.com
gog auth alias set personal me@gmail.com

# エイリアス一覧
gog auth alias list

# エイリアス削除
gog auth alias unset work
```

### サービスアカウント（Workspace）

```bash
# サービスアカウント設定
gog auth service-account set you@yourdomain.com --key ~/service-account.json

# ステータス確認
gog auth service-account status you@yourdomain.com

# 削除
gog auth service-account unset you@yourdomain.com

# Keep用サービスアカウント（Workspaceのみ）
gog auth keep you@yourdomain.com --key ~/service-account.json
```

### キーリング管理

```bash
# キーリングバックエンド確認
gog auth keyring

# バックエンド変更
gog auth keyring file      # 暗号化ファイル
gog auth keyring keychain  # macOSキーチェーン
```

## Gmail詳細コマンド

### メール設定

```bash
# 自動転送設定
gog gmail autoforward get
gog gmail autoforward enable --email forward@example.com
gog gmail autoforward disable

# 転送先アドレス管理
gog gmail forwarding list
gog gmail forwarding add --email forward@example.com

# 送信者アドレス管理
gog gmail sendas list
gog gmail sendas create --email alias@example.com

# 不在通知設定
gog gmail vacation get
gog gmail vacation enable --subject "不在です" --message "〇月〇日まで不在です"
gog gmail vacation disable

# 代理人管理
gog gmail delegates list
gog gmail delegates add --email delegate@example.com
gog gmail delegates remove --email delegate@example.com
```

### バッチ操作

```bash
# 複数メッセージ削除
gog gmail batch delete <messageId1> <messageId2> <messageId3>

# 複数メッセージにラベル操作
gog gmail batch modify <messageId1> <messageId2> --add STARRED --remove INBOX
```

### Pub/Sub通知（リアルタイム監視）

```bash
# ウォッチ開始
gog gmail watch start --topic projects/<project>/topics/<topic> --label INBOX

# ローカルサーバー起動
gog gmail watch serve --bind 127.0.0.1 --token <shared-secret> \
  --hook-url http://127.0.0.1:18789/hooks/agent

# 履歴取得
gog gmail history --since <historyId>
```

### メール追跡

```bash
# 追跡セットアップ
gog gmail track setup --worker-url https://gog-email-tracker.<acct>.workers.dev

# 開封確認
gog gmail track opens <tracking_id>
gog gmail track opens --to recipient@example.com

# 追跡ステータス
gog gmail track status
```

## Calendar詳細コマンド

### カレンダー管理

```bash
# カレンダー一覧
gog calendar calendars

# アクセス権限確認
gog calendar acl <calendarId>

# カラーパレット
gog calendar colors

# 現在時刻（タイムゾーン指定）
gog calendar time --timezone America/New_York

# ユーザー一覧
gog calendar users
```

### チームカレンダー

```bash
# チームの予定表示
gog calendar team engineering@company.com --today
gog calendar team engineering@company.com --week

# 空き時間確認
gog calendar team engineering@company.com --freebusy

# 特定イベント検索
gog calendar team engineering@company.com --query "standup"
```

### 特殊イベントタイプ

```bash
# フォーカスタイム
gog calendar create primary --event-type focus-time \
  --from 2025-01-15T13:00:00Z --to 2025-01-15T14:00:00Z

# 不在
gog calendar create primary --event-type out-of-office \
  --from 2025-01-20 --to 2025-01-21 --all-day

# 勤務場所
gog calendar create primary --event-type working-location \
  --working-location-type office --working-office-label "本社" \
  --from 2025-01-22 --to 2025-01-23

# ショートカットコマンド
gog calendar focus-time --from 2025-01-15T13:00:00Z --to 2025-01-15T14:00:00Z
gog calendar out-of-office --from 2025-01-20 --to 2025-01-21 --all-day
gog calendar working-location --type office --office-label "本社" \
  --from 2025-01-22 --to 2025-01-23
```

### 時間提案

```bash
# 時間提案ページを開く
gog calendar propose-time <calendarId> <eventId>
gog calendar propose-time <calendarId> <eventId> --open

# 辞退しつつ時間提案
gog calendar propose-time <calendarId> <eventId> --decline --comment "17時はいかがでしょうか？"
```

## Sheets詳細コマンド

### データフォーマット

```bash
# 太字フォーマット適用
gog sheets format <spreadsheetId> 'Sheet1!A1:B2' \
  --format-json '{"textFormat":{"bold":true}}' \
  --format-fields 'userEnteredFormat.textFormat.bold'

# 入力規則をコピー
gog sheets update <spreadsheetId> 'Sheet1!A1:C1' 'new|row|data' \
  --copy-validation-from 'Sheet1!A2:C2'

gog sheets append <spreadsheetId> 'Sheet1!A:C' 'new|row|data' \
  --copy-validation-from 'Sheet1!A2:C2'
```

## People API

```bash
# 自分の情報
gog people me

# ユーザー情報取得
gog people get people/<userId>

# ユーザー検索
gog people search "田中太郎" --max 5

# 関係情報
gog people relations
gog people relations people/<userId> --type manager
```

## Groups（Workspace）

```bash
# グループ一覧
gog groups list

# グループメンバー
gog groups members engineering@company.com
```

## Keep（Workspaceのみ）

```bash
# ノート一覧
gog keep list --account you@yourdomain.com

# ノート取得
gog keep get <noteId> --account you@yourdomain.com

# ノート検索
gog keep search "買い物" --account you@yourdomain.com

# 添付ファイル取得
gog keep attachment <attachmentName> --account you@yourdomain.com --out ./attachment.bin
```

## Classroom詳細コマンド

### コース管理

```bash
# コース一覧（役割フィルター）
gog classroom courses list --role teacher

# コース作成
gog classroom courses create --name "数学 101"

# コース更新
gog classroom courses update <courseId> --name "数学 102"

# アーカイブ
gog classroom courses archive <courseId>
gog classroom courses unarchive <courseId>

# URL取得
gog classroom courses url <courseId>
```

### 名簿管理

```bash
# 名簿表示
gog classroom roster <courseId>
gog classroom roster <courseId> --students

# 生徒追加
gog classroom students add <courseId> <userId>

# 教師追加
gog classroom teachers add <courseId> <userId>
```

### 課題管理

```bash
# 課題作成
gog classroom coursework create <courseId> \
  --title "宿題1" --type ASSIGNMENT --state PUBLISHED

# 課題更新
gog classroom coursework update <courseId> <courseworkId> --title "更新された宿題"

# 個別割り当て
gog classroom coursework assignees <courseId> <courseworkId> \
  --mode INDIVIDUAL_STUDENTS --add-student <studentId>
```

### 提出物管理

```bash
# 提出物一覧
gog classroom submissions list <courseId> <courseworkId>

# 採点
gog classroom submissions grade <courseId> <courseworkId> <submissionId> --grade 85

# 返却
gog classroom submissions return <courseId> <courseworkId> <submissionId>

# 提出
gog classroom submissions turn-in <courseId> <courseworkId> <submissionId>

# 取り消し
gog classroom submissions reclaim <courseId> <courseworkId> <submissionId>
```

### トピック・教材

```bash
# トピック一覧
gog classroom topics list <courseId>

# トピック作成
gog classroom topics create <courseId> --name "第1章"

# 教材一覧
gog classroom materials list <courseId>

# 教材作成
gog classroom materials create <courseId> --title "シラバス" --state PUBLISHED
```

### 招待・保護者

```bash
# 招待一覧
gog classroom invitations list

# 招待作成
gog classroom invitations create <courseId> <userId> --role student

# 招待承諾
gog classroom invitations accept <invitationId>

# 保護者一覧
gog classroom guardians list <studentId>

# 保護者招待
gog classroom guardian-invitations create <studentId> --email parent@example.com
```

## 設定コマンド

```bash
# 設定ファイルパス
gog config path

# 設定一覧
gog config list

# 設定キー一覧
gog config keys

# 設定取得・設定・削除
gog config get default_timezone
gog config set default_timezone Asia/Tokyo
gog config unset default_timezone
```

## シェル補完

```bash
gog completion bash   >> ~/.bashrc
gog completion zsh    >> ~/.zshrc
gog completion fish   >> ~/.config/fish/completions/gog.fish
gog completion powershell  # PowerShellプロファイルに追加
```

## 設定ファイル例

設定ファイルの場所：
- macOS: `~/Library/Application Support/gogcli/config.json`
- Linux: `~/.config/gogcli/config.json`
- Windows: `%AppData%\gogcli\config.json`

```json5
{
  // キーリングバックエンド
  keyring_backend: "file",

  // デフォルトタイムゾーン
  default_timezone: "Asia/Tokyo",

  // アカウントエイリアス
  account_aliases: {
    work: "work@company.com",
    personal: "me@gmail.com"
  },

  // アカウントごとのクライアント
  account_clients: {
    "work@company.com": "work"
  },

  // ドメインごとのクライアント
  client_domains: {
    "company.com": "work"
  }
}
```
