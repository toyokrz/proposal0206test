# document-ppt スキル - 詳細ガイド

高品質レイアウトPPTスライド生成スキルの詳細使用方法

## 目次

1. [概要](#概要)
2. [セットアップ](#セットアップ)
3. [基本的な使い方](#基本的な使い方)
4. [詳細仕様](#詳細仕様)
5. [デザインシステム](#デザインシステム)
6. [スライドレイアウト一覧](#スライドレイアウト一覧)
7. [カスタマイズ](#カスタマイズ)
8. [トラブルシューティング](#トラブルシューティング)

---

## 概要

`/document-ppt` スキルは、document-skills:pptx（PptxGenJS）を使用して、プロフェッショナルなレイアウトとデザインのPowerPointプレゼンテーションを自動生成します。

### 特徴

- **高品質レイアウト**: SmartArt風のカード形式、アイコン付きレイアウト
- **デザイン統一**: Ocean Gradientカラーパレット、ダーク/ライト構造
- **迅速な生成**: 2-3分で完成（画像生成なし）
- **無料**: GCP APIコスト不要
- **編集しやすい**: PowerPointでそのまま編集可能

---

## セットアップ

### 必要な環境

1. **document-skills:pptx スキル**

   ```bash
   # インストール済みか確認
   /plugin list
   ```

2. **PptxGenJS（グローバルインストール）**

   ```bash
   npm install -g pptxgenjs
   ```

3. **python-pptx（検証用）**

   ```bash
   pip install python-pptx
   ```

### 動作確認

```bash
# シンプルなテストPPTXを生成
node create_simple_test.js

# PowerPointで開いて確認
start project/simple_test.pptx
```

---

## 基本的な使い方

### コマンド形式

```bash
# 案件名を指定
/document-ppt 案件名

# ファイルパスを直接指定
/document-ppt project/overview/01_sales/案件名_ご提案書.md
```

### 実行例

```bash
# 例1: 案件名から提案書を自動検索
/document-ppt テストプロジェクト

# 例2: 提案書ファイルを直接指定
/document-ppt project/overview/01_sales/テストプロジェクト_ご提案書.md
```

### 生成されるファイル

| ファイル | 説明 | 保存先 |
|---------|------|--------|
| `{案件名}_ご提案書.pptx` | PowerPointファイル | 提案書と同じディレクトリ |

---

## 詳細仕様

### スライド構成

| スライド種別 | 枚数 | 内容 |
|------------|------|------|
| タイトルスライド | 1枚 | 提案書タイトル、サブタイトル、日付 |
| 課題スライド | 1-3枚 | 現状の課題（番号付きアイコン） |
| 解決策スライド | 1-3枚 | 解決のアイデア（カード形式3列） |
| 機能概要スライド | 2-10枚 | 主要機能（2カラムレイアウト） |
| まとめスライド | 1枚 | 次のステップ、CTAメッセージ |

### 詳細度による違い

| 詳細度 | スライド枚数 | 内容 |
|--------|-------------|------|
| **シンプル版** | 5-8枚 | 課題・解決策・主要機能のみ |
| **標準版** | 10-15枚 | 課題・解決策・機能一覧・ROI分析 |
| **詳細版** | 15-20枚 | 全項目を詳細に説明 |

---

## デザインシステム

### カラーパレット

8種類のカラーパレットから選択可能です。パレット定義は `.claude/ppt-templates/color-palettes.json` にあります。

| パレット名 | Primary | Secondary | 推奨業種 |
|-----------|---------|-----------|---------|
| **ocean-gradient**（デフォルト） | 青 #2563EB | 緑 #10B981 | IT・テクノロジー、教育 |
| **midnight-executive** | 紺 #1E2761 | アイスブルー #CADCFC | 金融・保険、製造業 |
| **teal-trust** | ティール #028090 | シーフォーム #00A896 | 医療・ヘルスケア |
| **forest-moss** | 森 #2C5F2D | 苔 #97BC62 | 環境・エネルギー |
| **coral-energy** | コーラル #F96167 | 金 #F9E795 | 小売・EC |
| **warm-terracotta** | テラコッタ #B85042 | 砂 #E7E8D1 | 不動産・建設 |
| **sage-calm** | セージ #84B59F | ユーカリ #69A297 | 教育、医療 |
| **cherry-bold** | チェリー #990011 | オフホワイト #FCF6F5 | 飲食・サービス |

**使用例**:
```bash
/document-ppt {案件名} --palette midnight-executive
```

**Ocean Gradient（デフォルト）の詳細**:

| カラー | Hex | RGB | 用途 |
|--------|-----|-----|------|
| Primary | `2563EB` | rgb(37, 99, 235) | ドミナント色（青系） |
| Secondary | `10B981` | rgb(16, 185, 129) | アクセント色（緑系） |
| Dark Background | `1E2761` | rgb(30, 39, 97) | タイトル・まとめ背景 |
| Light Background | `F9FAFB` | rgb(249, 250, 251) | コンテンツ背景 |
| White | `FFFFFF` | rgb(255, 255, 255) | テキスト（ダーク背景時） |
| Gray | `6B7280` | rgb(107, 114, 128) | 説明テキスト |
| Dark Text | `1F2937` | rgb(31, 41, 55) | メインテキスト（ライト背景時） |

### レイアウト構造

**ダーク/ライト構造**（Sandwich Structure）:
- タイトルスライド: ダーク背景
- コンテンツスライド: ライト背景
- まとめスライド: ダーク背景

**視覚的モチーフ**:
- 円形アイコン（番号付き）
- カード形式レイアウト（3列）
- グラデーション風背景装飾（透明度付き円形）

---

## スライドレイアウト一覧

### 1. タイトルスライド

**構成要素**:
- ダーク背景（`1E2761`）
- 大きな円形装飾（左上・右下）
- タイトル（54pt、中央配置）
- サブタイトル（アクセントボックス、緑色）
- 日付表示（16pt）

**実装例**:
```javascript
const slide1 = pres.addSlide();
slide1.background = { color: '1E2761' };

// 円形装飾（左上）
slide1.addShape(pres.shapes.OVAL, {
  x: -1.5, y: -1, w: 3, h: 3,
  fill: { color: '2563EB', transparency: 70 }
});

// タイトル
slide1.addText('提案書タイトル', {
  x: 1.0, y: 2.0, w: 8.0, h: 1.5,
  fontSize: 54, bold: true, color: 'FFFFFF',
  align: 'center', valign: 'middle'
});
```

---

### 2. 課題スライド

**構成要素**:
- ヘッダーバー（青色、`2563EB`）
- タイトル（40pt、白色）
- 番号付き円形アイコン（各課題）
- テキスト行（タイトル22pt + 説明14pt）

**レイアウト**:
```
[ヘッダーバー: 現状の課題]

(1) [課題ボックス]
    課題タイトル
    課題説明

(2) [課題ボックス]
    課題タイトル
    課題説明

(3) [課題ボックス]
    課題タイトル
    課題説明
```

---

### 3. 解決策スライド

**構成要素**:
- ヘッダーバー（緑色、`10B981`）
- タイトル（40pt、白色）
- カード形式3列レイアウト
- 各カード: アイコン（円形、番号付き） + タイトル + 説明 + 詳細

**レイアウト**:
```
[ヘッダーバー: 解決のアイデア]

[カード1]    [カード2]    [カード3]
  (1)          (2)          (3)
タイトル1    タイトル2    タイトル3
説明1        説明2        説明3
詳細1        詳細2        詳細3
```

---

### 4. 機能概要スライド

**構成要素**:
- ヘッダーバー
- 2カラムレイアウト
- アイコン + テキスト行

**レイアウト**:
```
[ヘッダーバー: 機能概要]

(1) 機能名1     (4) 機能名4
    説明1           説明4

(2) 機能名2     (5) 機能名5
    説明2           説明5

(3) 機能名3     (6) 機能名6
    説明3           説明6
```

---

### 5. まとめスライド

**構成要素**:
- ダーク背景（`1E2761`）
- 円形装飾（左下・右上）
- タイトル（44pt、白色）
- コンテンツボックス（白色、ROUNDED_RECTANGLE）
- CTAメッセージ（24pt + 20pt太字）

**実装例**:
```javascript
const slide4 = pres.addSlide();
slide4.background = { color: '1E2761' };

// コンテンツボックス
slide4.addShape(pres.shapes.ROUNDED_RECTANGLE, {
  x: 1.5, y: 3.0, w: 7.0, h: 2.5,
  fill: { color: 'FFFFFF' }
});

// CTAメッセージ
slide4.addText([
  { text: '詳細なヒアリングを実施し、\n', options: { fontSize: 24 } },
  { text: 'お気軽にご相談ください。', options: { fontSize: 20, bold: true, color: '10B981' } }
], {
  x: 1.8, y: 3.3, w: 6.4, h: 1.8,
  align: 'center', valign: 'middle'
});
```

---

## カスタマイズ

### カラーパレットの変更

提案書の内容に応じて、カラーパレットを選択できます。

**利用可能なカラーパレット**:

| パレット名 | Primary | Secondary | Accent |
|-----------|---------|-----------|--------|
| **Ocean Gradient** | `2563EB` (青) | `10B981` (緑) | `1E2761` (濃紺) |
| **Forest & Moss** | `2C5F2D` (森) | `97BC62` (苔) | `F5F5F5` (クリーム) |
| **Coral Energy** | `F96167` (コーラル) | `F9E795` (金) | `2F3C7E` (紺) |
| **Warm Terracotta** | `B85042` (テラコッタ) | `E7E8D1` (砂) | `A7BEAE` (セージ) |

**カラーパレットの選択方法**:

実装時に `COLORS` オブジェクトを変更します。

```javascript
// カラーパレット変更例（Forest & Moss）
const COLORS = {
  primary: '2C5F2D',      // 森
  secondary: '97BC62',    // 苔
  darkBg: '1E2937',       // ダーク背景
  lightBg: 'F5F5F5',      // クリーム背景
  // ...
};
```

---

### アスペクト比の変更

スライドのアスペクト比を変更できます。

| アスペクト比 | PptxGenJS設定 | サイズ | 用途 |
|------------|--------------|--------|------|
| 4:3（標準） | `LAYOUT_4x3` | 10.0 x 7.5 inches | 従来のプロジェクター、印刷資料 |
| 16:9（ワイド） | `LAYOUT_16x9` | 10.0 x 5.625 inches | 現代的なディスプレイ、Zoom |
| 16:10（ワイド） | `LAYOUT_16x10` | 10.0 x 6.25 inches | ワイドスクリーン |

**変更方法**:
```javascript
pres.layout = 'LAYOUT_16x9';  // デフォルト: LAYOUT_4x3
```

---

## トラブルシューティング

### よくある問題と解決方法

#### 1. PPTXファイルが生成されない

**原因**: PptxGenJSがインストールされていない

**解決策**:
```bash
npm install -g pptxgenjs
```

---

#### 2. PowerPointで開けない / ファイルが破損している

**原因**: 色コードに `#` プレフィックスを使用している

**解決策**:
```javascript
// ❌ 間違い
color: '#2563EB'

// ✅ 正しい
color: '2563EB'
```

---

#### 3. テキストが図形に重なる

**原因**: テキストボックスのマージンが考慮されていない

**解決策**:
```javascript
// テキストボックスのマージンを0に設定
slide.addText('タイトル', {
  x: 0.5, y: 0.3, w: 9.0, h: 0.6,
  margin: 0  // マージンを0に
});
```

---

#### 4. 円形が楕円になる

**原因**: 幅と高さが異なる

**解決策**:
```javascript
// ❌ 楕円になる
slide.addShape(pres.shapes.OVAL, {
  x: 1.0, y: 1.0, w: 1.0, h: 0.6
});

// ✅ 正円になる
slide.addShape(pres.shapes.OVAL, {
  x: 1.0, y: 1.0, w: 1.0, h: 1.0
});
```

---

#### 5. シャドウが正しく表示されない

**原因**: 8文字Hex色コードを使用している

**解決策**:
```javascript
// ❌ 間違い（8文字Hex）
shadow: { color: '00000020', blur: 6, offset: 2 }

// ✅ 正しい（opacity使用）
shadow: { color: '000000', opacity: 0.12, blur: 6, offset: 2 }
```

---

## 参考資料

### 公式ドキュメント

- document-skills:pptx Base Directory: `C:\Users\onesm\.claude\plugins\cache\anthropic-agent-skills\document-skills\a5bcdd7e58cd\skills\pptx`
- PptxGenJS Tutorial: `pptxgenjs.md`
- Design Guidelines: `README.md`（公式スキル内）

### サンプルコード

- シンプルテスト: `scripts/create_simple_test.js`
- 包括的テスト: `scripts/create_comprehensive_test.js`
- Python検証: `scripts/test_ppt_simple.py`, `scripts/test_ppt_enhanced.py`

### テスト結果レポート

- Phase 1 テスト結果: `docs/test-results-phase1.md`

---

## 次のステップ

1. **Phase 3: 実際の提案書でテスト実装**
   - 既存の提案書Markdownを使用してPPTXを生成
   - レイアウトの確認と調整

2. **Phase 4: オーケストレーターへの統合**
   - `post-meeting-orchestrator` にPPT生成選択肢を追加
   - `/ppt`, `/gemini-ppt`, `/document-ppt` の使い分けガイド

3. **CLAUDE.md の更新**
   - PPT生成方式の比較表
   - 使い分けガイドライン

---

## 変更履歴

| 日付 | バージョン | 変更内容 |
|------|-----------|---------|
| 2026-02-06 | v1.0 | 初版作成 |
