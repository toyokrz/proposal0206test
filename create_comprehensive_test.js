#!/usr/bin/env node
/**
 * 包括的テスト: デザイン要素を含むプレゼンテーション作成
 * - Ocean Gradient カラーパレット
 * - アイコン付き円形要素
 * - カード形式レイアウト
 * - グラデーション風背景装飾
 */

const pptxgen = require('pptxgenjs');

// カラーパレット（Ocean Gradient inspired）
const COLORS = {
  primary: '2563EB',      // 青（ドミナント）
  secondary: '10B981',    // 緑（アクセント）
  darkBg: '1E2761',       // 濃紺（背景）
  lightBg: 'F9FAFB',      // 薄いグレー（コンテンツ背景）
  white: 'FFFFFF',
  gray: '6B7280',
  darkText: '1F2937'
};

// プレゼンテーション作成
const pres = new pptxgen();

// スライドサイズ設定（4:3）
pres.layout = 'LAYOUT_4x3';

// ==========================================
// スライド1: タイトルスライド（ダーク背景）
// ==========================================
const slide1 = pres.addSlide();

// 背景色
slide1.background = { color: COLORS.darkBg };

// 大きな円形装飾（左上）
slide1.addShape(pres.shapes.OVAL, {
  x: -1.5,
  y: -1,
  w: 3,
  h: 3,
  fill: { color: COLORS.primary, transparency: 70 },
  line: { type: 'none' }
});

// 小さな円形装飾（右下）
slide1.addShape(pres.shapes.OVAL, {
  x: 8.5,
  y: 5.5,
  w: 2,
  h: 2,
  fill: { color: COLORS.secondary, transparency: 60 },
  line: { type: 'none' }
});

// タイトル
slide1.addText('テスト提案書', {
  x: 1.0,
  y: 2.0,
  w: 8.0,
  h: 1.5,
  fontSize: 54,
  bold: true,
  color: COLORS.white,
  align: 'center',
  valign: 'middle'
});

// サブタイトル（アクセントボックス）
slide1.addShape(pres.shapes.ROUNDED_RECTANGLE, {
  x: 2.5,
  y: 4.0,
  w: 5.0,
  h: 0.8,
  fill: { color: COLORS.secondary },
  line: { type: 'none' }
});

slide1.addText('デザインスキル活用版', {
  x: 2.5,
  y: 4.0,
  w: 5.0,
  h: 0.8,
  fontSize: 20,
  bold: true,
  color: COLORS.white,
  align: 'center',
  valign: 'middle'
});

// 日付
slide1.addText('2026年2月', {
  x: 1.0,
  y: 5.5,
  w: 8.0,
  h: 0.5,
  fontSize: 16,
  color: 'CADCFC',
  align: 'center'
});

// ==========================================
// スライド2: 課題スライド（アイコン + テキスト行）
// ==========================================
const slide2 = pres.addSlide();
slide2.background = { color: COLORS.lightBg };

// ヘッダーバー
slide2.addShape(pres.shapes.RECTANGLE, {
  x: 0,
  y: 0,
  w: 10,
  h: 1.2,
  fill: { color: COLORS.primary },
  line: { type: 'none' }
});

// タイトル
slide2.addText('現状の課題', {
  x: 0.5,
  y: 0.3,
  w: 9.0,
  h: 0.6,
  fontSize: 40,
  bold: true,
  color: COLORS.white,
  margin: 0
});

// 課題リスト（アイコン + テキスト行形式）
const issues = [
  { num: 1, text: '業務が煩雑', desc: '手作業が多く、ミスが発生しやすい', color: COLORS.primary },
  { num: 2, text: '情報共有が困難', desc: 'データが分散し、連携が取りづらい', color: COLORS.secondary },
  { num: 3, text: '属人化のリスク', desc: '担当者に依存し、引き継ぎが困難', color: 'F59E0B' }
];

issues.forEach((issue, i) => {
  const yPos = 2.0 + i * 1.5;

  // アイコン（円）
  slide2.addShape(pres.shapes.OVAL, {
    x: 1.0,
    y: yPos,
    w: 0.6,
    h: 0.6,
    fill: { color: issue.color },
    line: { color: COLORS.white, width: 2 }
  });

  // 番号
  slide2.addText(issue.num.toString(), {
    x: 1.0,
    y: yPos,
    w: 0.6,
    h: 0.6,
    fontSize: 28,
    bold: true,
    color: COLORS.white,
    align: 'center',
    valign: 'middle'
  });

  // 課題ボックス
  slide2.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: 2.0,
    y: yPos,
    w: 7.0,
    h: 1.2,
    fill: { color: COLORS.white },
    line: { color: issue.color, width: 2 }
  });

  // 課題タイトル
  slide2.addText(issue.text, {
    x: 2.3,
    y: yPos + 0.15,
    w: 6.4,
    h: 0.4,
    fontSize: 22,
    bold: true,
    color: COLORS.darkText
  });

  // 課題説明
  slide2.addText(issue.desc, {
    x: 2.3,
    y: yPos + 0.6,
    w: 6.4,
    h: 0.4,
    fontSize: 14,
    color: COLORS.gray
  });
});

// ==========================================
// スライド3: 解決策スライド（カード形式3列）
// ==========================================
const slide3 = pres.addSlide();
slide3.background = { color: COLORS.lightBg };

// ヘッダーバー
slide3.addShape(pres.shapes.RECTANGLE, {
  x: 0,
  y: 0,
  w: 10,
  h: 1.2,
  fill: { color: COLORS.secondary },
  line: { type: 'none' }
});

// タイトル
slide3.addText('解決のアイデア', {
  x: 0.5,
  y: 0.3,
  w: 9.0,
  h: 0.6,
  fontSize: 40,
  bold: true,
  color: COLORS.white,
  margin: 0
});

// 解決策カード（3列）
const solutions = [
  { num: 1, title: 'システム化', desc: '業務の効率化', detail: 'ワークフロー自動化' },
  { num: 2, title: 'クラウド基盤', desc: '情報共有の促進', detail: 'リアルタイム連携' },
  { num: 3, title: 'マニュアル整備', desc: '標準化の実現', detail: '誰でも対応可能に' }
];

solutions.forEach((solution, i) => {
  const xPos = 0.8 + i * 3.0;

  // カード背景
  slide3.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: xPos,
    y: 2.2,
    w: 2.8,
    h: 3.5,
    fill: { color: COLORS.white },
    line: { color: COLORS.secondary, width: 2 }
  });

  // アイコン（円）
  slide3.addShape(pres.shapes.OVAL, {
    x: xPos + 0.9,
    y: 2.5,
    w: 1.0,
    h: 1.0,
    fill: { color: COLORS.secondary },
    line: { type: 'none' }
  });

  // 番号
  slide3.addText(solution.num.toString(), {
    x: xPos + 0.9,
    y: 2.5,
    w: 1.0,
    h: 1.0,
    fontSize: 36,
    bold: true,
    color: COLORS.white,
    align: 'center',
    valign: 'middle'
  });

  // タイトル
  slide3.addText(solution.title, {
    x: xPos + 0.2,
    y: 3.7,
    w: 2.4,
    h: 0.5,
    fontSize: 22,
    bold: true,
    color: COLORS.darkText,
    align: 'center'
  });

  // 説明
  slide3.addText(solution.desc, {
    x: xPos + 0.2,
    y: 4.3,
    w: 2.4,
    h: 0.4,
    fontSize: 16,
    color: COLORS.gray,
    align: 'center'
  });

  // 詳細
  slide3.addText(solution.detail, {
    x: xPos + 0.2,
    y: 4.8,
    w: 2.4,
    h: 0.4,
    fontSize: 14,
    italic: true,
    color: COLORS.secondary,
    align: 'center'
  });
});

// ==========================================
// スライド4: まとめスライド（ダーク背景 + CTA）
// ==========================================
const slide4 = pres.addSlide();
slide4.background = { color: COLORS.darkBg };

// 大きな円形装飾（左下）
slide4.addShape(pres.shapes.OVAL, {
  x: -1,
  y: 4.5,
  w: 2.5,
  h: 2.5,
  fill: { color: COLORS.secondary, transparency: 70 },
  line: { type: 'none' }
});

// 小さな円形装飾（右上）
slide4.addShape(pres.shapes.OVAL, {
  x: 8.5,
  y: -0.5,
  w: 2,
  h: 2,
  fill: { color: COLORS.primary, transparency: 60 },
  line: { type: 'none' }
});

// タイトル
slide4.addText('次のステップ', {
  x: 1.0,
  y: 1.5,
  w: 8.0,
  h: 1.0,
  fontSize: 44,
  bold: true,
  color: COLORS.white,
  align: 'center'
});

// コンテンツボックス
slide4.addShape(pres.shapes.ROUNDED_RECTANGLE, {
  x: 1.5,
  y: 3.0,
  w: 7.0,
  h: 2.5,
  fill: { color: COLORS.white },
  line: { type: 'none' }
});

// メッセージ
slide4.addText([
  { text: '詳細なヒアリングを実施し、\n', options: { fontSize: 24, color: COLORS.darkText } },
  { text: '具体的な提案書を作成いたします。\n\n', options: { fontSize: 24, color: COLORS.darkText } },
  { text: 'お気軽にご相談ください。', options: { fontSize: 20, bold: true, color: COLORS.secondary } }
], {
  x: 1.8,
  y: 3.3,
  w: 6.4,
  h: 1.8,
  align: 'center',
  valign: 'middle'
});

// ファイル保存
const outputPath = 'project/comprehensive_test.pptx';

pres.writeFile({ fileName: outputPath })
  .then(() => {
    console.log('[OK] Comprehensive test presentation created: ' + outputPath);
    console.log('[OK] Slide count: 4');
    console.log('[OK] Design elements implemented:');
    console.log('     - Ocean Gradient color palette');
    console.log('     - Dark/light structure (title & conclusion dark)');
    console.log('     - Icon circles with numbers');
    console.log('     - Card-style 3-column layout');
    console.log('     - Gradient-style background decorations');
  })
  .catch((err) => {
    console.error('[ERROR] Failed to create presentation:', err);
    process.exit(1);
  });
