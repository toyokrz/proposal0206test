# Microsoft Office Suite スキル

Anthropic公式のDocument Skillsを使用して、Word、Excel、PowerPoint、PDFの作成・編集を行います。

## 概要

このスキルは、以下のMicrosoft Office形式のドキュメントを作成・編集できます：

- **DOCX (Word)**: 文書作成、変更追跡、コメント挿入
- **XLSX (Excel)**: スプレッドシート作成、数式、データ分析
- **PPTX (PowerPoint)**: プレゼンテーション作成、スライド編集
- **PDF**: PDF生成、フォーム抽出、データ抽出

## セットアップ

このスキルを使用する前に、Anthropic公式のDocument Skillsプラグインをインストールする必要があります。

### インストール方法

```bash
# プラグインマーケットプレイスを登録（初回のみ）
/plugin marketplace add anthropics/skills

# Document Skillsをインストール
/plugin install document-skills@anthropic-agent-skills
```

または、Claude Codeのブラウザ UI から：
1. `Browse and install plugins` を選択
2. `anthropic-agent-skills` を選択
3. `document-skills` を選択
4. `Install now` をクリック

## 使用方法

### Word (DOCX) - 文書作成

```
提案書をWord形式で作成してください。
以下の内容を含めてください：
- 会社概要
- 提案内容
- 価格表
```

### Excel (XLSX) - スプレッドシート作成

```
見積書をExcel形式で作成してください。
以下のシートを含めてください：
- 機能一覧と単価
- 合計金額の計算
- 前提条件
```

### PowerPoint (PPTX) - プレゼンテーション作成

```
営業プレゼンテーションをPowerPoint形式で作成してください。
以下のスライドを含めてください：
- タイトルスライド
- 課題と解決策
- 提案内容
- スケジュールと価格
```

**注意**: 既存の `/ppt` スキル（Marp + Gemini画像生成）とは別のスキルです。
- `/ppt`: Markdownベースでカスタム画像生成
- `/ms-office-suite`: 公式のPPTX直接編集

### PDF - PDF生成・操作

```
提案書をPDF形式で作成してください。
既存のMarkdownファイルから変換してください。
```

## 既存スキルとの連携

### 提案書作成フローでの活用

```
1. /proposal で提案書をMarkdown形式で作成
2. /ms-office-suite でWord/PDF形式に変換
```

### 機能一覧作成フローでの活用

```
1. /features で機能一覧をMarkdown形式で作成
2. /ms-office-suite でExcel形式に変換
```

### プレゼンテーション作成の使い分け

| シーン | 推奨スキル | 理由 |
|--------|-----------|------|
| カスタム画像が必要 | `/ppt` | Gemini画像生成が利用可能 |
| 標準的なスライド | `/ms-office-suite` | 公式PPTX直接編集で柔軟 |

## 出力ファイルの保存場所

- **提案書 (DOCX/PDF)**: `project/` ディレクトリ
- **見積書 (XLSX)**: `project/specifications/01_sales/` ディレクトリ
- **プレゼン (PPTX)**: `project/` ディレクトリ

## 技術仕様

### サポートされる機能

#### DOCX
- 変更追跡（Track Changes）
- コメント挿入
- OOXML直接編集
- 書式設定

#### XLSX
- 数式と関数
- データ検証
- 条件付き書式
- グラフ作成

#### PPTX
- テンプレートベースの作成
- スライドレイアウト編集
- テキスト置換
- 画像挿入

#### PDF
- フォーム入力
- データ抽出
- テキスト抽出
- 文書マージ

## トラブルシューティング

### プラグインがインストールされていない場合

```
Error: Document skills plugin not found
```

**解決方法**: 上記の「セットアップ」セクションに従ってプラグインをインストールしてください。

### ファイル形式エラー

既存のファイルを編集する場合は、ファイルパスを正確に指定してください。

## 参考リンク

- [Anthropic Skills Repository](https://github.com/anthropics/skills)
- [Agent Skills 仕様](http://agentskills.io)
- [Claude でスキルを使用する](https://support.claude.com/en/articles/12512180-using-skills-in-claude)
- [カスタムスキル作成ガイド](https://support.claude.com/en/articles/12512198-creating-custom-skills)

## ライセンスと注意事項

- このスキルは Anthropic 公式の Document Skills を使用します
- Source-available ライセンス（Apache 2.0 ではありません）
- 本番環境での使用前に十分なテストを実施してください
