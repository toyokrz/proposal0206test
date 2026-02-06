# PPTテンプレート管理

このディレクトリにはPowerPointプレゼンテーション生成用のテンプレートとルールを格納します。

## ディレクトリ構造

```
.claude/ppt-templates/
├── README.md                    # このファイル
├── template.pptx                # デフォルトのPPTXテンプレート
├── custom/                      # カスタムテンプレート格納先
│   └── {company}_template.pptx  # 会社別テンプレート
├── rules/                       # スライド生成ルール
│   ├── image-prompt-guidelines.md
│   └── proposal-structure-rules.md
├── templates/                   # Markdownテンプレート（スライド構成）
│   ├── simple-slide.md
│   ├── standard-slide.md
│   └── detailed-slide.md
└── color-palettes.json          # カラーパレット定義
```

## テンプレートの使い方

### 1. デフォルトテンプレート使用

`.claude/ppt-templates/template.pptx` をベースに資料を生成します。

```bash
/document-ppt {案件名} --template default
```

### 2. カスタムテンプレート使用

会社や案件専用のテンプレートを使用する場合:

1. `.claude/ppt-templates/custom/` にテンプレートPPTXを配置
2. ファイル名: `{識別名}_template.pptx`

```bash
/document-ppt {案件名} --template custom/{識別名}
```

### 3. 自動生成（テンプレートなし）

テンプレートを使用せず、カラーパレットを指定してスタイリッシュなレイアウトを自動生成:

```bash
/document-ppt {案件名} --palette ocean-gradient
```

## カラーパレット

`color-palettes.json` で定義されたカラーパレットから選択できます。

| パレット名 | Primary | Secondary | 特徴 |
|-----------|---------|-----------|------|
| ocean-gradient | #2563EB (青) | #10B981 (緑) | デフォルト、信頼性・成長 |
| forest-moss | #2C5F2D (森) | #97BC62 (苔) | 自然・環境 |
| coral-energy | #F96167 (コーラル) | #F9E795 (金) | 活気・エネルギー |
| warm-terracotta | #B85042 (テラコッタ) | #E7E8D1 (砂) | 温かみ・親しみ |
| midnight-executive | #1E2761 (紺) | #CADCFC (アイスブルー) | 高級感・プロフェッショナル |
| teal-trust | #028090 (ティール) | #00A896 (シーフォーム) | 信頼・安定 |

## テンプレート作成ガイド

### PPTXテンプレートの要件

1. **スライドマスターの定義**
   - タイトルスライドレイアウト
   - コンテンツスライドレイアウト（ヘッダー付き）
   - 2カラムレイアウト
   - まとめスライドレイアウト

2. **プレースホルダーの命名**
   - `title`: タイトルテキスト
   - `subtitle`: サブタイトル
   - `content`: メインコンテンツ
   - `date`: 日付

3. **カラースキームの設定**
   - テーマカラーを設定（Primary, Secondary, Accent1-6）
   - フォントテーマを設定

### 推奨フォント

| 用途 | 日本語 | 英語 |
|------|--------|------|
| 見出し | ヒラギノ角ゴ Pro, メイリオ | Arial Black, Calibri Bold |
| 本文 | ヒラギノ角ゴ ProN, 游ゴシック | Arial, Calibri |

## 注意事項

- テンプレートPPTXは5MB以下を推奨
- 画像埋め込みは最小限に
- フォントはシステム標準フォントを使用
- 著作権に注意（会社ロゴ等は適切に管理）
