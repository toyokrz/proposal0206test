# Microsoft Office Suite スキル 使い方ガイド

このガイドでは、Anthropic公式のDocument Skillsを使用してWord、Excel、PowerPoint、PDFファイルを作成・編集する方法を説明します。

## 📦 セットアップ

### 1. プラグインのインストール

このスキルを使用する前に、Anthropic公式のDocument Skillsプラグインをインストールする必要があります。

```bash
# ステップ1: プラグインマーケットプレイスを登録（初回のみ）
/plugin marketplace add anthropics/skills

# ステップ2: Document Skillsをインストール
/plugin install document-skills@anthropic-agent-skills
```

### 2. インストールの確認

```bash
# インストール済みプラグインを確認
/plugin list
```

`document-skills@anthropic-agent-skills` が表示されればOKです。

## 🎯 基本的な使い方

### Word (DOCX) - 提案書・報告書の作成

```
/ms-office-suite

提案書をWord形式で作成してください。

【案件情報】
- 案件名: ECサイトリニューアル
- 顧客: ABC株式会社
- 予算: 500万円

【内容】
1. 会社概要
2. 提案背景と課題
3. 解決策の提示
4. 実装スケジュール
5. 見積金額

フォーマットは標準的なビジネス文書でお願いします。
```

**出力場所**: `project/ABC_ECサイトリニューアル_提案書.docx`

### Excel (XLSX) - 見積書・機能一覧の作成

```
/ms-office-suite

見積書をExcel形式で作成してください。

【案件情報】
- 案件名: 在庫管理システム開発
- 項目:
  - 基本設計: 80万円
  - 開発費: 300万円
  - テスト: 50万円
  - 運用保守（月額）: 10万円

【シート構成】
1. 見積概要シート
2. 詳細見積シート
3. 前提条件シート

合計金額を自動計算する数式を入れてください。
```

**出力場所**: `project/specifications/01_sales/在庫管理システム_見積書.xlsx`

### PowerPoint (PPTX) - プレゼンテーション作成

```
/ms-office-suite

営業プレゼンテーションをPowerPoint形式で作成してください。

【テーマ】
AI活用による業務効率化提案

【スライド構成】
1. タイトルスライド
2. 現状の課題
3. 解決策の提示
4. 導入効果（ROI）
5. スケジュール
6. 価格とサポート体制

シンプルでビジネス向けのデザインでお願いします。
```

**出力場所**: `project/AI活用_提案プレゼン.pptx`

### PDF - PDF生成・変換

```
/ms-office-suite

既存の提案書（Markdown）をPDF形式に変換してください。

【変換元】
project/ABC_提案書.md

【要件】
- 目次を自動生成
- ページ番号を追加
- ヘッダーに会社ロゴを配置（placeholder）
```

**出力場所**: `project/ABC_提案書.pdf`

## 🔄 既存スキルとの連携

### パターン1: Markdown → Office形式への変換

```bash
# ステップ1: Markdownで提案書を作成
/proposal

# ステップ2: Word形式に変換
/ms-office-suite
上記の提案書をWord形式に変換してください。
```

### パターン2: 機能一覧をExcel化

```bash
# ステップ1: Markdownで機能一覧を作成
/features

# ステップ2: Excel形式に変換
/ms-office-suite
上記の機能一覧をExcel形式に変換してください。
各機能を行として、工数・優先度を列として整理してください。
```

### パターン3: プレゼンテーション作成の使い分け

| シーン | 使用スキル | 理由 |
|--------|-----------|------|
| **高品質レイアウト重視** | `/document-ppt` | SmartArt風カード形式、アイコン付きレイアウト |
| **カスタム画像が必要** | `/gemini-ppt` | Gemini画像生成で独自ビジュアル作成 |
| **標準的なビジネススライド** | `/ms-office-suite` | 公式PPTX編集で高度な機能利用 |
| **素早くスライド作成** | `/ppt` | python-pptxで即座に変換 |

## 📋 実践的なワークフロー例

### ワークフロー1: 商談準備（提案書パック作成）

```bash
# 1. 商談準備フェーズ
/prep
# → 商談戦略と初回商談レジュメが生成される

# 2. 商談後フェーズ
/post-meeting
# → 議事録、フロー図、機能一覧、提案書（Markdown）が生成される

# 3. Office形式に変換
/ms-office-suite
以下のファイルをOffice形式に変換してください：
- 提案書 → Word (.docx)
- 機能一覧 → Excel (.xlsx)
- 提案サマリー → PowerPoint (.pptx)
- 最終提案書 → PDF (.pdf)
```

### ワークフロー2: 見積書作成

```bash
# 1. 機能一覧を作成
/features

# 2. Excelで見積書を作成
/ms-office-suite
上記の機能一覧から見積書を作成してください。

【見積書仕様】
- シート1: 見積概要（合計金額、納期、前提条件）
- シート2: 機能別見積（機能名、工数、単価、小計）
- シート3: オプション機能（追加費用）

合計金額は自動計算する数式を入れてください。
```

### ワークフロー3: 顧客送付パッケージ

```bash
# 1. 提案資料を作成
/proposal

# 2. 複数形式で出力
/ms-office-suite
以下の3形式で提案資料を出力してください：
1. Word形式（編集可能版）
2. PDF形式（確定版）
3. PowerPoint形式（プレゼン用、要約版）
```

## 🎨 高度な機能

### Word (DOCX)

```
/ms-office-suite

提案書をWord形式で作成してください。

【高度な要件】
- 変更履歴（Track Changes）を有効化
- コメント機能で注釈を追加
- 目次を自動生成
- スタイルを「見出し1」「見出し2」で階層化
- ページ番号とヘッダー/フッターを追加
```

### Excel (XLSX)

```
/ms-office-suite

工数見積書をExcel形式で作成してください。

【高度な要件】
- 条件付き書式（工数が100時間以上なら赤色）
- データ検証（ドロップダウンリスト）
- VLOOKUP関数で単価を参照
- ピボットテーブルで集計
- グラフを自動生成
```

### PowerPoint (PPTX)

```
/ms-office-suite

提案プレゼンテーションをPowerPoint形式で作成してください。

【高度な要件】
- マスタースライドでテーマを統一
- アニメーション効果（フェードイン）
- スライドノート（発表者用メモ）
- SmartArtで図解
- グラフを埋め込み
```

## ⚙️ トラブルシューティング

### エラー1: プラグインが見つからない

```
Error: Document skills plugin not found
```

**解決方法**: プラグインをインストールしてください。
```bash
/plugin install document-skills@anthropic-agent-skills
```

### エラー2: ファイル形式エラー

```
Error: Invalid file format
```

**解決方法**: ファイル拡張子を明示的に指定してください。
```
/ms-office-suite
提案書.docx として保存してください。
```

### エラー3: 既存ファイルの編集ができない

```
Error: File not found
```

**解決方法**: 正確なファイルパスを指定してください。
```
/ms-office-suite
c:/Users/onesm/.../project/提案書.docx を編集してください。
```

## 🔗 参考リンク

- [Anthropic Skills Repository](https://github.com/anthropics/skills)
- [Claude Code Skills ドキュメント](https://code.claude.com/docs/en/skills)
- [Agent Skills 仕様](http://agentskills.io)
- [コミュニティ Office Skills](https://github.com/tfriedel/claude-office-skills)

## 📝 注意事項

1. **プラグインのインストールが必須**: このスキルは公式プラグインに依存しています
2. **Source-availableライセンス**: Open Sourceではなく、Source-availableです
3. **本番環境での使用**: 十分なテストを実施してから使用してください
4. **PPTスキルとの使い分け**: レイアウト重視なら `/document-ppt`、画像生成なら `/gemini-ppt`、迅速なら `/ppt` を使用

## 💡 ヒント

- **ファイル名を明示**: 「提案書.docx」のように拡張子を含めて指定すると確実です
- **既存ファイルの参照**: 「project/配下の提案書.md を変換」のように、既存ファイルから変換すると効率的です
- **複数形式の一括出力**: 「Word、Excel、PDFの3形式で出力」のように一度に指定できます
- **テンプレート活用**: 「標準的なビジネス文書フォーマットで」のように指定すると、適切なスタイルが適用されます
