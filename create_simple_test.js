#!/usr/bin/env node
/**
 * Simple test presentation with 2 slides
 */

const pptxgen = require('pptxgenjs');

// Create presentation
const pres = new pptxgen();

// Slide settings (4:3 aspect ratio)
pres.layout = 'LAYOUT_4x3';
pres.author = 'Claude Code';
pres.title = 'Test Presentation';

// ==========================================
// Slide 1: Title Slide
// ==========================================
const slide1 = pres.addSlide();

// Background color
slide1.background = { color: 'F9FAFB' };

// Title
slide1.addText('Test Presentation', {
  x: 1.0,
  y: 3.0,
  w: 8.0,
  h: 1.5,
  fontSize: 44,
  bold: true,
  color: '1F2937',
  align: 'center',
  valign: 'middle'
});

// ==========================================
// Slide 2: Content Slide
// ==========================================
const slide2 = pres.addSlide();

// Background color
slide2.background = { color: 'F9FAFB' };

// Content text
slide2.addText('This is a test', {
  x: 1.0,
  y: 3.0,
  w: 8.0,
  h: 1.5,
  fontSize: 32,
  color: '1F2937',
  align: 'center',
  valign: 'middle'
});

// Save file
const outputPath = 'project/simple_test.pptx';

pres.writeFile({ fileName: outputPath })
  .then(() => {
    console.log('[OK] Simple test presentation created: ' + outputPath);
    console.log('[OK] Slide count: 2');
    console.log('[OK] Aspect ratio: 4:3 (10 x 7.5 inches)');
  })
  .catch((err) => {
    console.error('[ERROR] Failed to create presentation:', err);
    process.exit(1);
  });
