#!/usr/bin/env node
/**
 * document-ppt: 高品質レイアウトPPTスライド生成スクリプト
 *
 * 機能:
 * - テンプレートベース生成
 * - カラーパレット選択による自動生成
 * - 提案書Markdownからの構造解析
 *
 * Usage:
 *   node create_document_ppt.js --input proposal.md --output output.pptx [options]
 *
 * Options:
 *   --template default|custom/{name}  テンプレートを使用
 *   --palette ocean-gradient|...      カラーパレットを指定
 *   --aspect-ratio 4:3|16:9           アスペクト比
 */

const pptxgen = require('pptxgenjs');
const fs = require('fs');
const path = require('path');

// カラーパレット読み込み
const PALETTES_PATH = path.join(__dirname, '../.claude/ppt-templates/color-palettes.json');
let PALETTES = {};
try {
  const palettesData = fs.readFileSync(PALETTES_PATH, 'utf8');
  PALETTES = JSON.parse(palettesData);
} catch (e) {
  console.log('[WARN] color-palettes.json not found, using default palette');
}

// デフォルトのカラーパレット
const DEFAULT_PALETTE = {
  primary: '2563EB',
  secondary: '10B981',
  darkBg: '1E2761',
  lightBg: 'F9FAFB',
  accent: 'F59E0B',
  white: 'FFFFFF',
  gray: '6B7280',
  darkText: '1F2937',
  lightText: 'CADCFC'
};

/**
 * カラーパレットを取得
 */
function getPalette(paletteName) {
  if (PALETTES.palettes && PALETTES.palettes[paletteName]) {
    return PALETTES.palettes[paletteName];
  }
  return DEFAULT_PALETTE;
}

/**
 * 提案書Markdownを解析してスライドデータを抽出
 */
function parseProposalMarkdown(content) {
  const data = {
    title: '',
    subtitle: '',
    date: new Date().toLocaleDateString('ja-JP', { year: 'numeric', month: 'long' }),
    challenges: [],
    solutions: [],
    features: [],
    conclusion: {
      title: '次のステップ',
      message: '詳細なヒアリングを実施し、\n具体的な提案書を作成いたします。',
      cta: 'お気軽にご相談ください。'
    }
  };

  // タイトル抽出（最初のH1）
  const titleMatch = content.match(/^#\s+(.+)$/m);
  if (titleMatch) {
    data.title = titleMatch[1].trim();
  }

  // 課題セクション抽出
  const challengeSection = content.match(/##\s*(?:課題|現状の課題|背景)[\s\S]*?(?=##|$)/i);
  if (challengeSection) {
    const bullets = challengeSection[0].match(/[-*]\s+(.+)/g);
    if (bullets) {
      data.challenges = bullets.slice(0, 5).map((b, i) => ({
        num: i + 1,
        text: b.replace(/^[-*]\s+/, '').split(/[:：]/)[0].trim(),
        desc: b.includes(':') || b.includes('：')
          ? b.split(/[:：]/).slice(1).join(':').trim()
          : ''
      }));
    }
  }

  // 解決策セクション抽出
  const solutionSection = content.match(/##\s*(?:解決策|ソリューション|提案|解決のアイデア)[\s\S]*?(?=##|$)/i);
  if (solutionSection) {
    const bullets = solutionSection[0].match(/[-*]\s+(.+)/g);
    if (bullets) {
      data.solutions = bullets.slice(0, 6).map((b, i) => ({
        num: i + 1,
        title: b.replace(/^[-*]\s+/, '').split(/[:：]/)[0].trim(),
        desc: b.includes(':') || b.includes('：')
          ? b.split(/[:：]/).slice(1).join(':').trim()
          : '',
        detail: ''
      }));
    }
  }

  // 機能セクション抽出
  const featureSection = content.match(/##\s*(?:機能|主要機能|機能一覧)[\s\S]*?(?=##|$)/i);
  if (featureSection) {
    const bullets = featureSection[0].match(/[-*]\s+(.+)/g);
    if (bullets) {
      data.features = bullets.slice(0, 10).map((b, i) => ({
        num: i + 1,
        name: b.replace(/^[-*]\s+/, '').split(/[:：]/)[0].trim(),
        desc: b.includes(':') || b.includes('：')
          ? b.split(/[:：]/).slice(1).join(':').trim()
          : ''
      }));
    }
  }

  return data;
}

/**
 * タイトルスライドを作成
 */
function createTitleSlide(pres, data, colors) {
  const slide = pres.addSlide();
  slide.background = { color: colors.darkBg };

  // 円形装飾（左上）
  slide.addShape(pres.shapes.OVAL, {
    x: -1.5, y: -1, w: 3, h: 3,
    fill: { color: colors.primary, transparency: 70 },
    line: { type: 'none' }
  });

  // 円形装飾（右下）
  slide.addShape(pres.shapes.OVAL, {
    x: 8.5, y: 5.5, w: 2, h: 2,
    fill: { color: colors.secondary, transparency: 60 },
    line: { type: 'none' }
  });

  // タイトル
  slide.addText(data.title || 'ご提案書', {
    x: 1.0, y: 2.0, w: 8.0, h: 1.5,
    fontSize: 54, bold: true, color: colors.white,
    align: 'center', valign: 'middle'
  });

  // サブタイトルボックス
  if (data.subtitle) {
    slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x: 2.5, y: 4.0, w: 5.0, h: 0.8,
      fill: { color: colors.secondary },
      line: { type: 'none' }
    });
    slide.addText(data.subtitle, {
      x: 2.5, y: 4.0, w: 5.0, h: 0.8,
      fontSize: 20, bold: true, color: colors.white,
      align: 'center', valign: 'middle'
    });
  }

  // 日付
  slide.addText(data.date, {
    x: 1.0, y: 5.5, w: 8.0, h: 0.5,
    fontSize: 16, color: colors.lightText,
    align: 'center'
  });

  return slide;
}

/**
 * 課題スライドを作成
 */
function createChallengeSlide(pres, data, colors) {
  if (!data.challenges || data.challenges.length === 0) return null;

  const slide = pres.addSlide();
  slide.background = { color: colors.lightBg };

  // ヘッダーバー
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 0, y: 0, w: 10, h: 1.2,
    fill: { color: colors.primary },
    line: { type: 'none' }
  });

  // タイトル
  slide.addText('現状の課題', {
    x: 0.5, y: 0.3, w: 9.0, h: 0.6,
    fontSize: 40, bold: true, color: colors.white,
    margin: 0
  });

  // 課題リスト
  const challengeColors = [colors.primary, colors.secondary, colors.accent || 'F59E0B'];

  data.challenges.forEach((challenge, i) => {
    const yPos = 2.0 + i * 1.2;
    const itemColor = challengeColors[i % challengeColors.length];

    // アイコン（円）
    slide.addShape(pres.shapes.OVAL, {
      x: 1.0, y: yPos, w: 0.6, h: 0.6,
      fill: { color: itemColor },
      line: { color: colors.white, width: 2 }
    });

    // 番号
    slide.addText(challenge.num.toString(), {
      x: 1.0, y: yPos, w: 0.6, h: 0.6,
      fontSize: 28, bold: true, color: colors.white,
      align: 'center', valign: 'middle'
    });

    // 課題ボックス
    slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x: 2.0, y: yPos, w: 7.0, h: 1.0,
      fill: { color: colors.white },
      line: { color: itemColor, width: 2 }
    });

    // 課題タイトル
    slide.addText(challenge.text, {
      x: 2.3, y: yPos + 0.15, w: 6.4, h: 0.35,
      fontSize: 20, bold: true, color: colors.darkText
    });

    // 課題説明
    if (challenge.desc) {
      slide.addText(challenge.desc, {
        x: 2.3, y: yPos + 0.55, w: 6.4, h: 0.35,
        fontSize: 14, color: colors.gray
      });
    }
  });

  return slide;
}

/**
 * 解決策スライドを作成（カード形式）
 */
function createSolutionSlide(pres, data, colors) {
  if (!data.solutions || data.solutions.length === 0) return null;

  const slide = pres.addSlide();
  slide.background = { color: colors.lightBg };

  // ヘッダーバー
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 0, y: 0, w: 10, h: 1.2,
    fill: { color: colors.secondary },
    line: { type: 'none' }
  });

  // タイトル
  slide.addText('解決のアイデア', {
    x: 0.5, y: 0.3, w: 9.0, h: 0.6,
    fontSize: 40, bold: true, color: colors.white,
    margin: 0
  });

  // カード（最大3列）
  const cardsPerRow = Math.min(data.solutions.length, 3);
  const cardWidth = 2.8;
  const startX = (10 - (cardsPerRow * cardWidth + (cardsPerRow - 1) * 0.2)) / 2;

  data.solutions.slice(0, 3).forEach((solution, i) => {
    const xPos = startX + i * (cardWidth + 0.2);

    // カード背景
    slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x: xPos, y: 2.2, w: cardWidth, h: 3.5,
      fill: { color: colors.white },
      line: { color: colors.secondary, width: 2 }
    });

    // アイコン（円）
    slide.addShape(pres.shapes.OVAL, {
      x: xPos + (cardWidth - 1.0) / 2, y: 2.5, w: 1.0, h: 1.0,
      fill: { color: colors.secondary },
      line: { type: 'none' }
    });

    // 番号
    slide.addText(solution.num.toString(), {
      x: xPos + (cardWidth - 1.0) / 2, y: 2.5, w: 1.0, h: 1.0,
      fontSize: 36, bold: true, color: colors.white,
      align: 'center', valign: 'middle'
    });

    // タイトル
    slide.addText(solution.title, {
      x: xPos + 0.2, y: 3.7, w: cardWidth - 0.4, h: 0.5,
      fontSize: 20, bold: true, color: colors.darkText,
      align: 'center'
    });

    // 説明
    if (solution.desc) {
      slide.addText(solution.desc, {
        x: xPos + 0.2, y: 4.3, w: cardWidth - 0.4, h: 0.8,
        fontSize: 14, color: colors.gray,
        align: 'center'
      });
    }
  });

  return slide;
}

/**
 * 機能概要スライドを作成（2カラム）
 */
function createFeatureSlide(pres, data, colors) {
  if (!data.features || data.features.length === 0) return null;

  const slide = pres.addSlide();
  slide.background = { color: colors.lightBg };

  // ヘッダーバー
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 0, y: 0, w: 10, h: 1.2,
    fill: { color: colors.primary },
    line: { type: 'none' }
  });

  // タイトル
  slide.addText('主要機能', {
    x: 0.5, y: 0.3, w: 9.0, h: 0.6,
    fontSize: 40, bold: true, color: colors.white,
    margin: 0
  });

  // 2カラムレイアウト
  const leftFeatures = data.features.filter((_, i) => i % 2 === 0);
  const rightFeatures = data.features.filter((_, i) => i % 2 === 1);

  const drawFeatureColumn = (features, startX) => {
    features.forEach((feature, i) => {
      const yPos = 1.8 + i * 1.0;

      // アイコン（円）
      slide.addShape(pres.shapes.OVAL, {
        x: startX, y: yPos, w: 0.5, h: 0.5,
        fill: { color: colors.primary },
        line: { type: 'none' }
      });

      // 番号
      slide.addText(feature.num.toString(), {
        x: startX, y: yPos, w: 0.5, h: 0.5,
        fontSize: 20, bold: true, color: colors.white,
        align: 'center', valign: 'middle'
      });

      // 機能名
      slide.addText(feature.name, {
        x: startX + 0.7, y: yPos, w: 3.5, h: 0.3,
        fontSize: 16, bold: true, color: colors.darkText
      });

      // 説明
      if (feature.desc) {
        slide.addText(feature.desc, {
          x: startX + 0.7, y: yPos + 0.35, w: 3.5, h: 0.5,
          fontSize: 12, color: colors.gray
        });
      }
    });
  };

  drawFeatureColumn(leftFeatures, 0.8);
  drawFeatureColumn(rightFeatures, 5.2);

  return slide;
}

/**
 * まとめスライドを作成
 */
function createConclusionSlide(pres, data, colors) {
  const slide = pres.addSlide();
  slide.background = { color: colors.darkBg };

  // 円形装飾（左下）
  slide.addShape(pres.shapes.OVAL, {
    x: -1, y: 4.5, w: 2.5, h: 2.5,
    fill: { color: colors.secondary, transparency: 70 },
    line: { type: 'none' }
  });

  // 円形装飾（右上）
  slide.addShape(pres.shapes.OVAL, {
    x: 8.5, y: -0.5, w: 2, h: 2,
    fill: { color: colors.primary, transparency: 60 },
    line: { type: 'none' }
  });

  // タイトル
  slide.addText(data.conclusion?.title || '次のステップ', {
    x: 1.0, y: 1.5, w: 8.0, h: 1.0,
    fontSize: 44, bold: true, color: colors.white,
    align: 'center'
  });

  // コンテンツボックス
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: 1.5, y: 3.0, w: 7.0, h: 2.5,
    fill: { color: colors.white },
    line: { type: 'none' }
  });

  // メッセージ
  const message = data.conclusion?.message || '詳細なヒアリングを実施し、\n具体的な提案書を作成いたします。';
  const cta = data.conclusion?.cta || 'お気軽にご相談ください。';

  slide.addText([
    { text: message + '\n\n', options: { fontSize: 22, color: colors.darkText } },
    { text: cta, options: { fontSize: 20, bold: true, color: colors.secondary } }
  ], {
    x: 1.8, y: 3.3, w: 6.4, h: 1.8,
    align: 'center', valign: 'middle'
  });

  return slide;
}

/**
 * プレゼンテーションを生成
 */
async function generatePresentation(options) {
  const {
    inputFile,
    outputFile,
    template,
    palette = 'ocean-gradient',
    aspectRatio = '4:3'
  } = options;

  // カラーパレット取得
  const colors = getPalette(palette);

  // プレゼンテーション作成
  const pres = new pptxgen();

  // アスペクト比設定
  pres.layout = aspectRatio === '16:9' ? 'LAYOUT_16x9' : 'LAYOUT_4x3';
  pres.author = 'Claude Code';
  pres.title = 'Presentation';

  // 提案書読み込み・解析
  let data = {
    title: 'ご提案書',
    subtitle: '',
    date: new Date().toLocaleDateString('ja-JP', { year: 'numeric', month: 'long' }),
    challenges: [],
    solutions: [],
    features: [],
    conclusion: {}
  };

  if (inputFile && fs.existsSync(inputFile)) {
    const content = fs.readFileSync(inputFile, 'utf8');
    data = parseProposalMarkdown(content);
    console.log('[INFO] Proposal file loaded:', inputFile);
  } else {
    console.log('[INFO] No input file, using sample data');
    // サンプルデータ
    data.title = 'テスト提案書';
    data.subtitle = 'デザインスキル活用版';
    data.challenges = [
      { num: 1, text: '業務が煩雑', desc: '手作業が多く、ミスが発生しやすい' },
      { num: 2, text: '情報共有が困難', desc: 'データが分散し、連携が取りづらい' },
      { num: 3, text: '属人化のリスク', desc: '担当者に依存し、引き継ぎが困難' }
    ];
    data.solutions = [
      { num: 1, title: 'システム化', desc: '業務の効率化', detail: 'ワークフロー自動化' },
      { num: 2, title: 'クラウド基盤', desc: '情報共有の促進', detail: 'リアルタイム連携' },
      { num: 3, title: 'マニュアル整備', desc: '標準化の実現', detail: '誰でも対応可能に' }
    ];
    data.features = [
      { num: 1, name: 'ダッシュボード', desc: '業務状況を一覧表示' },
      { num: 2, name: 'タスク管理', desc: '進捗をリアルタイム管理' },
      { num: 3, name: 'レポート出力', desc: '自動レポート生成' },
      { num: 4, name: 'ユーザー管理', desc: '権限設定と認証' }
    ];
  }

  // スライド生成
  console.log('[INFO] Creating slides with palette:', palette);

  createTitleSlide(pres, data, colors);
  createChallengeSlide(pres, data, colors);
  createSolutionSlide(pres, data, colors);
  createFeatureSlide(pres, data, colors);
  createConclusionSlide(pres, data, colors);

  // 保存
  const output = outputFile || 'output.pptx';
  await pres.writeFile({ fileName: output });

  console.log('[OK] Presentation created:', output);
  console.log('[OK] Slides:', 5);
  console.log('[OK] Palette:', palette);
  console.log('[OK] Aspect ratio:', aspectRatio);

  return output;
}

// CLI実行
if (require.main === module) {
  const args = process.argv.slice(2);
  const options = {
    inputFile: null,
    outputFile: null,
    template: null,
    palette: 'ocean-gradient',
    aspectRatio: '4:3'
  };

  for (let i = 0; i < args.length; i++) {
    if (args[i] === '--input' && args[i + 1]) {
      options.inputFile = args[++i];
    } else if (args[i] === '--output' && args[i + 1]) {
      options.outputFile = args[++i];
    } else if (args[i] === '--template' && args[i + 1]) {
      options.template = args[++i];
    } else if (args[i] === '--palette' && args[i + 1]) {
      options.palette = args[++i];
    } else if (args[i] === '--aspect-ratio' && args[i + 1]) {
      options.aspectRatio = args[++i];
    }
  }

  generatePresentation(options).catch(err => {
    console.error('[ERROR]', err.message);
    process.exit(1);
  });
}

module.exports = { generatePresentation, parseProposalMarkdown, getPalette };
