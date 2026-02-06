---
name: gemini-ppt
description: 高品質PPTスライド生成。python-pptx + Gemini画像生成でプロフェッショナルなプレゼンテーションを作成。
---

# 高品質PPTスライド生成スキル

顧客向け提案資料（Markdown）をPowerPointスライドに変換します。
python-pptxライブラリとGemini 3 Pro Imageを使用して、カスタム画像付きの高品質なプレゼンテーションを作成します。

## 使用方法

```
/gemini-ppt {案件名}
```

または

```
/gemini-ppt project/overview/01_sales/{案件名}_ご提案書.md
```

## 処理フロー

### Step 1: GCP環境のチェック（必須）

**実行前に必ずGCP環境変数をチェックしてください。**

1. `config/.env`ファイルが存在するか確認
2. 以下の環境変数が設定されているか確認:
   - `GOOGLE_CLOUD_PROJECT`: GCPプロジェクトID
   - `GOOGLE_APPLICATION_CREDENTIALS`: サービスアカウントキーのJSONファイルパス

### Step 2: 環境未設定時の対応

**GCP環境変数が未設定の場合:**

1. **AskUserQuestionツールを使用してユーザーに必要な情報を提供してもらう**

必要な情報:
- GCPプロジェクトID
- サービスアカウントキーのJSONファイルパス（絶対パス）

質問例:
```
Gemini画像生成を使用するにはGCP環境の設定が必要です。
以下の情報を提供してください:

1. GCPプロジェクトID
2. サービスアカウントキーのJSONファイルパス（絶対パス）

※これらの情報は config/.env ファイルに保存され、.gitignore に含まれているため、GitHubには公開されません。
```

2. **提供された情報を`config/.env`に保存**

- `config/.env`ファイルが存在しない場合、`templates/.env.example`をコピーして作成
- 以下の形式で追記または更新:

```bash
# GCP設定（Gemini画像生成用、/gemini-ppt スキル用）
GOOGLE_CLOUD_PROJECT=ユーザー提供のプロジェクトID
GOOGLE_APPLICATION_CREDENTIALS=ユーザー提供のJSONファイルパス
```

3. **設定完了を確認**

- 環境変数ファイルの内容を確認
- ユーザーに設定完了を通知

### Step 3: エージェントへの委譲

環境チェックが完了したら、Taskツールで `gemini-/ppt スキル` エージェントを起動してください。

```
Task(
  subagent_type="gemini-/ppt スキル",
  prompt="以下の提案書を高品質PPTスライドに変換してください: {提案書パス}"
)
```

## 前提条件

- `{案件名}_ご提案書.md` が既に作成されていること
- GCP環境が設定されていること（画像生成に必要）
  - GOOGLE_APPLICATION_CREDENTIALS
  - GOOGLE_CLOUD_PROJECT
- Pythonライブラリがインストールされていること
  - `pip install -r scripts/requirements.txt`

## 出力ファイル

| ファイル | 説明 |
|---------|------|
| `{案件名}_ご提案書.pptx` | PowerPointファイル（画像埋め込み） |
| `proposal_ppt/*.png` | Gemini生成画像（PPTX埋め込み済み） |

## 詳細度対応

提案書の詳細度に応じてスライド枚数が変わります。

| 詳細度 | スライド枚数 |
|--------|-------------|
| シンプル版 | 5-8枚 |
| 標準版 | 10-15枚 |
| 詳細版 | 15-20枚 |

## アスペクト比選択

スライドのアスペクト比を選択できます。

| アスペクト比 | サイズ | 用途 |
|------------|--------|------|
| 4:3（標準） | 10 x 7.5 inches | 従来のプロジェクター、印刷資料 |
| 16:9（ワイド） | 10 x 5.625 inches | 現代的なディスプレイ、Zoomプレゼン |

デフォルトは4:3です。

## vs. /ppt の使い分け

| 項目 | `/gemini-ppt` (高品質) | `/ppt` (標準) |
|------|----------------------|--------------|
| **技術** | python-pptx + Gemini画像生成 | python-pptxのみ |
| **画像** | AI生成カスタム画像 | なし |
| **品質** | プロフェッショナルなビジュアル | 標準的なビジネススライド |
| **速度** | やや時間がかかる（3-5分） | 迅速（1-2分） |
| **コスト** | GCP APIコスト発生 | 無料 |
| **推奨シーン** | 顧客向け提案、重要プレゼン | 社内共有、簡易プレゼン |

## 注意事項

- 画像生成にはGCP APIコストが発生します
- GCP環境が未設定の場合、ユーザーに設定情報の入力を促します
- 提供された認証情報は `config/.env` に保存され、`.gitignore` に含まれているため、GitHubには公開されません
- 複雑なフロー図は自動的に画像生成されます
- PPTXは顧客環境での動作確認を推奨します
- PDF変換が必要な場合は、PowerPointから手動で変換してください

## 環境チェックスクリプト

GCP環境変数が正しく設定されているか確認するには、以下のスクリプトを実行してください。

```bash
bash scripts/check-gcp-env.sh
```

このスクリプトは以下をチェックします:
- `config/.env` ファイルの存在
- `GOOGLE_CLOUD_PROJECT` の設定
- `GOOGLE_APPLICATION_CREDENTIALS` の設定
- 認証ファイルの存在
