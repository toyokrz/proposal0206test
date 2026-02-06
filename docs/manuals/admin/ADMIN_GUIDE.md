# 管理者ガイド

営業支援AIエージェントシステムの管理者向けガイドです。

---

## 関連マニュアル

- **クイックスタートガイド**: `QUICK_START.md`（5分でセットアップ）
- **PM向けガイド**: `../pm/PM_DAILY_OPERATIONS.md`

---

## 1. 新規プロジェクトを始める

**簡単に始めたい方は `QUICK_START.md` を参照してください。**

### Step 1: リポジトリをクローン

Claude Codeで依頼：

> 「[リポジトリURL] をクローンして」

または手動で：

```bash
git clone [リポジトリURL]
cd [プロジェクト名]
```

### Step 2: 環境設定ファイルを作成

Claude Codeで依頼：

> 「templates/.env.example をコピーして config/.env を作成して」
> 「config/.env のスプレッドシートIDを [新しいID] に変更して」

必要な環境変数：
- `SPREADSHEET_ID` - スプレッドシートID
- `GOOGLE_SERVICE_ACCOUNT_EMAIL` - サービスアカウントメール
- `GOOGLE_CLOUD_PROJECT` - GCPプロジェクト（Gemini PPT用）
- `GOG_ACCOUNT` - gogcliのGoogleアカウント

### Step 3: スプレッドシートの共有設定

1. スプレッドシートを開く
2. 「共有」→ サービスアカウントのメールアドレスを追加
3. 権限を「編集者」に設定

### Step 4: 動作確認

Claude Codeで依頼：

> 「/sheet config で設定状況を確認して」

機能一覧が表示されればOKです。

### Step 5: PMに引き渡し

PMに以下を共有：
- リポジトリURL
- スプレッドシートURL
- PM向けマニュアル（`docs/manuals/pm/PM_DAILY_OPERATIONS.md`）

---

## 2. スプレッドシートの初期設定

### 新規スプレッドシートを作成する場合

Claude Codeで依頼：

```
/sheet config init
```

以下のシートが自動作成されます：
- 概要
- 機能一覧
- 画面一覧
- 技術構成
- アカウント

### 既存スプレッドシートを設定する場合

Claude Codeで依頼：

```
/sheet config set [スプレッドシートID]
```

---

## 3. 権限管理

### リポジトリへのアクセス権限

| 対象 | 権限 |
|------|------|
| 管理者 | Admin |
| PM | Write |

### スプレッドシートのアクセス権限

| 対象 | 権限 |
|------|------|
| サービスアカウント | 編集者 |
| PM | 編集者 |
| 顧客 | 閲覧者 or 編集者（案件による） |

### PMを追加する手順

1. リポジトリの Settings → Collaborators → Add people
2. PMのGitHubユーザー名を入力
3. 「Write」権限で招待
4. スプレッドシートにPMのGoogleアカウントを共有（編集権限）

---

## 4. 環境変数の設定

### config/.env の構成

```bash
# スプレッドシート連携（/sheet）
SPREADSHEET_ID=your_spreadsheet_id
SHEET_NAME=機能一覧
GOOGLE_SERVICE_ACCOUNT_EMAIL=xxx@project.iam.gserviceaccount.com

# Gemini PPT（/gemini-ppt）
GOOGLE_CLOUD_PROJECT=your-project-id
GOOGLE_APPLICATION_CREDENTIALS=/path/to/key.json

# gogcli
GOG_ACCOUNT=your-account@gmail.com
```

### 環境変数の取得方法

**SPREADSHEET_ID:**
- URLの `/d/` と `/edit` の間の文字列
- 例: `https://docs.google.com/spreadsheets/d/[SPREADSHEET_ID]/edit`

**GOOGLE_SERVICE_ACCOUNT_EMAIL:**
- Google Cloud Console → IAM → サービスアカウント
- メールアドレスをコピー

**GOOGLE_CLOUD_PROJECT:**
- Google Cloud Console のプロジェクトID

---

## 5. GCP設定（Gemini PPT用）

### サービスアカウントの作成

1. Google Cloud Console を開く
2. IAM と管理 → サービスアカウント
3. 「サービスアカウントを作成」
4. 名前を入力（例: `gemini-ppt-agent`）
5. 役割を付与:
   - Vertex AI ユーザー
   - Storage オブジェクト閲覧者
6. キーを作成（JSON形式）
7. キーファイルを安全な場所に保存

### 認証の設定

```bash
export GOOGLE_APPLICATION_CREDENTIALS=/path/to/service-account-key.json
export GOOGLE_CLOUD_PROJECT=your-project-id
```

---

## 6. トラブルシューティング

### 「スプレッドシートにアクセスできない」

**確認ポイント：**
1. `config/.env` が存在するか
2. `SPREADSHEET_ID` が正しいか
3. サービスアカウントにスプレッドシートの編集権限があるか

**解決方法：**
```bash
# 設定確認
/sheet config

# 権限確認（スプレッドシートの共有設定を確認）
```

### 「Gemini PPTが動かない」

**確認ポイント：**
1. `GOOGLE_CLOUD_PROJECT` が設定されているか
2. `GOOGLE_APPLICATION_CREDENTIALS` が正しいパスか
3. サービスアカウントに Vertex AI の権限があるか

**解決方法：**
```bash
# 環境変数確認
echo $GOOGLE_CLOUD_PROJECT
echo $GOOGLE_APPLICATION_CREDENTIALS

# ファイル存在確認
ls -la $GOOGLE_APPLICATION_CREDENTIALS
```

### 「gogcliが動かない」

**確認ポイント：**
1. gogcliがインストールされているか
2. 認証設定が完了しているか

**解決方法：**
```bash
# インストール確認
gog --version

# 認証設定
gog auth login
```

---

## 7. バックアップと復旧

### スプレッドシートのバックアップ

Claude Codeで依頼：

```
/sheet all pull
```

すべてのデータがローカルに保存されます。

### ローカルからの復旧

Claude Codeで依頼：

```
/sheet all push
```

**注意:** push前に必ず確認してください。

---

## 8. セキュリティ注意事項

### 機密情報の取り扱い

**絶対にコミットしてはいけないファイル:**
- `config/.env`
- `config/credentials.json`
- サービスアカウントキーファイル

これらは `.gitignore` に追加済みですが、誤ってコミットしないよう注意してください。

### アカウント情報の管理

スプレッドシートの「アカウント」シートには、パスワードやAPIキーを記載しないでください。
記載可能な情報：
- アカウントID
- メールアドレス
- URL
- 用途説明
