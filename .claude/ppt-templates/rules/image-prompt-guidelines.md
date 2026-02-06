# 画像生成プロンプト ガイドライン

Gemini 3 Pro Image（NanoBanana Pro）を使用した画像生成のガイドラインです。

## 基本方針

### 1. プロンプトの構造

```
[スタイル指定] + [具体的な内容] + [色・雰囲気の指定] + [除外要素]
```

### 2. 推奨スタイル

| 用途 | スタイル指定 |
|------|-------------|
| 業務フロー図 | `Clean, professional infographic style, flat design` |
| 概念図 | `Modern business illustration, minimalist, vector style` |
| アイコン | `Simple icon, flat design, single color` |
| 比較図 | `Professional comparison chart, clean layout` |
| タイムライン | `Timeline infographic, horizontal flow, modern style` |

### 3. 色指定

**推奨カラーパレット**:
- プライマリ: `#2563EB`（青）
- セカンダリ: `#10B981`（緑）
- アクセント: `#F59E0B`（オレンジ）
- 背景: `#F8FAFC`（ライトグレー）
- テキスト: `#1E293B`（ダークグレー）

**指定例**:
```
Color palette: primary blue (#2563EB), secondary green (#10B981), light gray background
```

## 画像タイプ別ガイドライン

### 1. 課題説明図

```
Professional business illustration showing [課題の内容].
Style: Clean, minimalist, modern office setting.
Elements: [具体的な要素].
Mood: Slightly frustrated but professional.
Colors: Muted tones with blue accents.
No text, no labels.
```

### 2. 解決策イメージ

```
Modern business solution illustration showing [解決策の内容].
Style: Bright, optimistic, clean design.
Elements: [具体的な要素].
Mood: Professional and efficient.
Colors: Vibrant blue and green accents on white background.
No text, no labels.
```

### 3. Before/After比較

```
Split comparison illustration:
Left side (Before): [現状の描写], muted colors, cluttered
Right side (After): [改善後の描写], bright colors, organized
Style: Clean infographic, flat design.
Clear visual contrast between the two sides.
No text, no labels.
```

### 4. フロー図の視覚化

**Mermaidダイアグラムをそのままプロンプトに含める**:

```
Create a professional flowchart visualization based on this structure:

[Mermaid記法をここに貼り付け]

Style: Clean, modern infographic.
Use connected boxes with arrows.
Colors: Blue for start/end, green for processes, yellow for decisions.
White background, professional look.
No text labels (will be added separately).
```

### 5. 機能アイコンセット

```
Set of [N] simple business icons for:
1. [機能1の説明]
2. [機能2の説明]
...

Style: Flat design, consistent line weight.
Colors: Single color (#2563EB) on transparent background.
Size: Equal dimensions for all icons.
```

## 除外すべき要素

以下の要素は常に除外指定する:

```
Negative prompt:
- Text, labels, captions
- Watermarks, logos
- Realistic human faces
- Complex 3D renders
- Photographic elements
- Cluttered backgrounds
```

## 品質チェックリスト

生成された画像は以下を確認:

- [ ] スライドの背景色と調和しているか
- [ ] 解像度が十分か（最低 1920x1080）
- [ ] テキストが含まれていないか
- [ ] ブランドカラーと一致しているか
- [ ] 意図した内容を正確に表現しているか

## 画像生成のタイミング

### 生成する場面
- 課題の視覚化が効果的な場合
- 解決策のイメージを伝えたい場合
- Before/After の比較を示す場合
- 複雑なフローを簡略化して見せたい場合

### 生成しない場面
- Mermaid記法で十分表現できる場合
- 単純な表や箇条書きで済む場合
- 具体的な画面イメージ（プロトタイプ）を見せる場合

## プロンプトテンプレート

### テンプレート1: 課題スライド用

```
Professional business illustration for a presentation slide.
Topic: [課題のテーマ]
Scene: [具体的なシーン描写]
Style: Modern, clean, minimalist illustration.
Mood: [雰囲気]
Colors: Corporate blue palette, white background.
Aspect ratio: 16:9
No text, no labels, no watermarks.
```

### テンプレート2: 解決策スライド用

```
Solution-focused business illustration for a presentation.
Concept: [解決策のコンセプト]
Visual metaphor: [視覚的メタファー]
Style: Bright, optimistic, professional infographic.
Elements: [具体的な要素]
Colors: Blue and green accents, light background.
Aspect ratio: 16:9
No text, no labels, no watermarks.
```

### テンプレート3: 比較スライド用

```
Before and after comparison illustration.
Before (left): [現状]
After (right): [改善後]
Style: Split-screen infographic, clean design.
Visual contrast: Muted vs bright colors.
Aspect ratio: 16:9
No text, no labels, no watermarks.
```
