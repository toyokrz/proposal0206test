# クイックスタートガイド

**5分で新しいプロジェクトをセットアップできます。**

---

## 事前準備

以下の情報を準備してください：

1. **スプレッドシートURL**（Googleスプレッドシート）
2. **gogcliの認証設定**が完了していること
3. **GCP環境**（Gemini PPTを使う場合のみ）

---

## 5分でセットアップ

### Step 1: プロジェクトフォルダを開く

Claude Codeでプロジェクトフォルダを開きます。

### Step 2: 環境変数ファイルを作成

Claude Codeで依頼：

```
templates/.env.example をコピーして config/.env を作成して
```

### Step 3: スプレッドシートIDを設定

Claude Codeで依頼：

```
config/.env のスプレッドシートIDを [あなたのスプレッドシートID] に変更して
```

**スプレッドシートIDの取得方法：**
- URL: `https://docs.google.com/spreadsheets/d/[SPREADSHEET_ID]/edit#gid=0`
- `[SPREADSHEET_ID]` の部分がIDです

### Step 4: gogcliアカウントを設定

Claude Codeで依頼：

```
config/.env のGOG_ACCOUNTを [あなたのGoogleアカウント] に変更して
```

### Step 5: 動作確認

Claude Codeで依頼：

```
/sheet config
```

設定情報が表示されればセットアップ完了です。

---

## セットアップ完了チェックリスト

- [ ] プロジェクトフォルダを開いた
- [ ] `config/.env` を作成した
- [ ] `SPREADSHEET_ID` を設定した
- [ ] `GOG_ACCOUNT` を設定した
- [ ] `/sheet config` で確認できた

---

## オプション: Gemini PPT設定

高品質PPTスライド（`/gemini-ppt`）を使う場合は、追加の設定が必要です。

### GCP環境変数を設定

Claude Codeで依頼：

```
config/.env に以下を追加して：
GOOGLE_CLOUD_PROJECT=[あなたのGCPプロジェクトID]
GOOGLE_APPLICATION_CREDENTIALS=[サービスアカウントキーのパス]
```

### 確認

Claude Codeで依頼：

```
/gemini-ppt の設定状況を確認して
```

---

## トラブルシューティング

### 「スプレッドシートにアクセスできない」

**確認ポイント：**
1. `SPREADSHEET_ID` が正しいか
2. `GOG_ACCOUNT` のアカウントにスプレッドシートの編集権限があるか
3. gogcliの認証が完了しているか

**解決方法：**

```bash
# gogcli認証
gog auth login

# 設定確認
/sheet config
```

### 「config/.env が見つからない」

**解決方法：**

Claude Codeで依頼：

```
templates/.env.example をコピーして config/.env を作成して
```

---

## 次のステップ

セットアップが完了したら：

1. **PMに引き渡す場合**: `docs/manuals/pm/PM_DAILY_OPERATIONS.md` を共有
2. **自分で使う場合**: `/prep` で商談準備を開始

---

## 参考マニュアル

| マニュアル | 内容 |
|-----------|------|
| `ADMIN_GUIDE.md` | 詳細な管理者ガイド |
| `../pm/PM_DAILY_OPERATIONS.md` | PM向け日常操作ガイド |
| `../pm/FEATURE_LIST_RULES.md` | 機能一覧の編集ルール |
| `../pm/QUICK_REFERENCE.md` | よく使う操作のリファレンス |
