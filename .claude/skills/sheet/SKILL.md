---
name: sheet
description: スプレッドシートとプロジェクト情報を双方向同期。概要、機能一覧、画面一覧、技術構成、アカウント情報を管理。
---

# /sheet - スプレッドシート連携スキル

プロジェクト情報をGoogleスプレッドシートと双方向同期するスキルです。gogcliを使用してスプレッドシートを操作します。

## このスキルを使用するタイミング

- プロジェクト情報をスプレッドシートで管理したい場合
- チームでプロジェクト情報を共有したい場合
- 機能一覧や画面一覧をスプレッドシートで編集したい場合
- ローカルのMarkdownファイルとスプレッドシートを同期したい場合

## 前提条件

- gogcliがインストール済みで認証設定が完了していること
- 環境変数`GOG_ACCOUNT`が設定されていること

セットアップについては `setup-guide.md` を参照してください。

## コマンド体系

```
/sheet {対象} {操作}
```

### 対象（Target）

| 対象 | 説明 | シート名 |
|------|------|----------|
| `overview` | プロジェクト概要 | 概要 |
| `features` | 機能一覧 | 機能一覧 |
| `screens` | 画面一覧 | 画面一覧 |
| `tech` | 技術構成 | 技術構成 |
| `accounts` | アカウント情報 | アカウント |
| `all` | 全データ | - |
| `config` | 設定管理 | - |

### 操作（Operation）

| 操作 | 説明 | 確認要否 |
|------|------|----------|
| `get` | データを取得してMarkdown表示 | 不要 |
| `pull` | シートをローカルに保存 | 要 |
| `push` | ローカルをシートに反映 | 要 |
| `add` | 新規行を追加 | 要 |

### 設定操作

| コマンド | 説明 |
|---------|------|
| `/sheet config` | 設定状況確認 |
| `/sheet config set <spreadsheetId>` | スプレッドシートID設定 |
| `/sheet config init` | 新規スプレッドシート作成 |

## コマンド例

### 設定

```bash
# 設定状況確認
/sheet config

# 既存スプレッドシートを設定
/sheet config set 1ABC...xyz

# 新規スプレッドシートを作成して設定
/sheet config init
```

### 概要（Overview）

```bash
# 概要を取得して表示
/sheet overview get

# 概要をスプレッドシートからローカルに同期
/sheet overview pull

# ローカルの概要をスプレッドシートに同期
/sheet overview push
```

### 機能一覧（Features）

```bash
# 機能一覧を取得して表示
/sheet features get

# 機能一覧をスプレッドシートからローカルに同期
/sheet features pull

# ローカルの機能一覧をスプレッドシートに同期
/sheet features push

# 新規機能を追加
/sheet features add
```

### 画面一覧（Screens）

```bash
# 画面一覧を取得して表示
/sheet screens get

# 画面一覧をスプレッドシートからローカルに同期
/sheet screens pull

# ローカルの画面一覧をスプレッドシートに同期
/sheet screens push

# 新規画面を追加
/sheet screens add
```

### 技術構成（Tech）

```bash
# 技術構成を取得して表示
/sheet tech get

# 技術構成をスプレッドシートからローカルに同期
/sheet tech pull

# ローカルの技術構成をスプレッドシートに同期
/sheet tech push
```

### アカウント情報（Accounts）

```bash
# アカウント情報を取得して表示
/sheet accounts get

# アカウント情報をスプレッドシートからローカルに同期
/sheet accounts pull

# ローカルのアカウント情報をスプレッドシートに同期
/sheet accounts push

# 新規アカウントを追加
/sheet accounts add
```

### 一括操作

```bash
# 全データをスプレッドシートからローカルに同期
/sheet all pull

# 全データをローカルからスプレッドシートに同期
/sheet all push
```

## AIアシスタントの指示

このスキルが呼び出されたとき：

### 1. 設定確認

まず`project/.sheet-config.json`の存在を確認します。

存在しない場合：
- ユーザーに設定が必要である旨を伝える
- `/sheet config init`（新規作成）または `/sheet config set <id>`（既存設定）を案内

### 2. コマンド解析

ユーザー入力からターゲットと操作を解析します。

```
/sheet {target} {operation} [options]
```

### 3. 操作の実行

#### config操作

**`/sheet config`（設定確認）**
1. `project/.sheet-config.json`を読み込む
2. 設定内容を表示

**`/sheet config set <spreadsheetId>`**
1. スプレッドシートの存在確認（`gog sheets metadata <id>`）
2. シート構成の確認
3. `project/.sheet-config.json`を作成・更新

**`/sheet config init`**
1. ユーザーに案件名を確認
2. 新規スプレッドシートを作成（`gog sheets create`）
3. 5つのシートを作成（概要、機能一覧、画面一覧、技術構成、アカウント）
4. 各シートにヘッダー行を設定
5. `project/.sheet-config.json`を作成

#### get操作（確認不要）

1. スプレッドシートからデータを取得（`gog sheets get`）
2. データをMarkdown形式で表示
3. ファイルには保存しない

#### pull操作（確認必要）

1. スプレッドシートからデータを取得
2. ローカルファイルへの保存内容を提示
3. **ユーザーに確認を求める**
4. 承認後、ローカルファイルに保存

#### push操作（確認必要）

1. ローカルファイルを読み込む
2. スプレッドシートへの更新内容を提示
3. **ユーザーに確認を求める**
4. 承認後、スプレッドシートを更新（`gog sheets update`）

#### add操作（確認必要）

1. ユーザーから追加項目の情報を収集（AskUserQuestion）
2. 追加内容を提示
3. **ユーザーに確認を求める**
4. 承認後、スプレッドシートに行を追加（`gog sheets append`）

### 4. ローカルファイルパス

| 対象 | ローカルファイルパス |
|------|---------------------|
| overview | `project/overview/{案件名}_overview.md` |
| features | `project/specifications/01_sales/{案件名}_features.md` |
| screens | `project/specifications/01_sales/{案件名}_screens.md` |
| tech | `project/specifications/01_sales/{案件名}_tech.md` |
| accounts | `project/specifications/01_sales/{案件名}_accounts.md` |

### 5. 機能一覧編集ルール（最重要）

**機能ID変更禁止:**

機能ID（B列）は一意の識別子です。**いかなる場合も変更・再採番は禁止**です。

**追加機能の管理:**

見積もり後に追加された機能は、大分類列（A列）を「追加」に設定して管理します。

| 大分類の値 | 意味 |
|-----------|------|
| 通常のカテゴリ | 見積もり時から存在する機能 |
| 追加 | 見積もり後に追加された機能 |

**スコープクリープ管理:**

追加費用が必要な場合は、備考列に **【要追加費用交渉】** を明記します。

**出典の明記:**

変更箇所には出典を明記してください：`（議事録: YYYY-MM-DD）`

### 6. セキュリティルール

**絶対に守るべきルール：**

1. **書き込み操作前は必ずユーザー確認**
   - `pull`、`push`、`add`操作は確認必須
   - `get`操作のみ確認不要

2. **アカウント情報の取り扱い**
   - パスワード、APIキー、シークレットは**絶対に記載しない**
   - アカウントIDやメールアドレスなど非機密情報のみ

3. **データの整合性**
   - push前に差分を表示
   - 大幅な変更がある場合は特に注意を促す

### 7. スプレッドシート書き込み時の禁止事項

以下の操作は**絶対に禁止**です：

- 列の追加・削除（既存の列構成を維持）
- 列の順序変更
- 大分類行の機能ID列以降に値を入力
- 顧客専用列の上書き（プロジェクトによって存在する場合）

## gogcliコマンドリファレンス

### スプレッドシート操作

```bash
# メタデータ取得
gog sheets metadata <spreadsheetId>

# データ読み取り（機能一覧は14列：A:N）
gog sheets get <spreadsheetId> 'シート名!A:N'

# データ更新
gog sheets update <spreadsheetId> 'シート名!A1' --values-json '[["a","b"],["c","d"]]'

# データ追加
gog sheets append <spreadsheetId> 'シート名!A:N' 'val1|val2|val3'

# 新規スプレッドシート作成
gog sheets create "スプレッドシート名" --sheets "概要,機能一覧,画面一覧,技術構成,アカウント"
```

## 追加リソース

- 列構成詳細: `templates/` ディレクトリを参照
- gogcliリファレンス: `.claude/skills/gogcli/reference.md`
- セットアップ: `setup-guide.md`
