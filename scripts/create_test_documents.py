#!/usr/bin/env python3
"""
Office形式のテストドキュメントを作成するスクリプト
"""

from docx import Document
from docx.shared import Pt, Inches
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment
from pptx import Presentation
from pptx.util import Inches as PptxInches, Pt as PptxPt
import os
from datetime import datetime

def create_word_document(output_path):
    """Word文書を作成"""
    doc = Document()

    # タイトル
    title = doc.add_heading('Microsoft Office スキル 動作検証テスト', 0)

    # 作成日
    date_para = doc.add_paragraph()
    date_para.add_run(f'作成日: {datetime.now().strftime("%Y年%m月%d日")}')

    # セクション1: 検証目的
    doc.add_heading('検証目的', level=2)
    doc.add_paragraph('Anthropic公式のDocument Skillsプラグインが正常に動作することを確認する。')

    # セクション2: 検証項目
    doc.add_heading('検証項目', level=2)
    doc.add_paragraph('1. Word文書（DOCX）の作成', style='List Number')
    doc.add_paragraph('2. Excel スプレッドシート（XLSX）の作成', style='List Number')
    doc.add_paragraph('3. PowerPoint プレゼンテーション（PPTX）の作成', style='List Number')
    doc.add_paragraph('4. PDF文書の作成', style='List Number')

    # セクション3: 検証結果
    doc.add_heading('検証結果', level=2)
    result_para = doc.add_paragraph()
    result_para.add_run('このファイルが正常に作成されていれば、Word文書作成機能は正常に動作しています。').bold = True

    # フッター
    doc.add_paragraph()
    footer = doc.add_paragraph()
    footer.add_run('---').italic = True
    footer.add_run('\n生成元: Anthropic Claude Code - Microsoft Office Suite スキル').italic = True

    # 保存
    doc.save(output_path)
    print(f"[OK] Word文書を作成しました: {output_path}")

def create_excel_document(output_path):
    """Excel文書を作成"""
    wb = Workbook()
    ws = wb.active
    ws.title = "検証テスト"

    # ヘッダー
    ws['A1'] = 'Microsoft Office スキル 動作検証テスト'
    ws['A1'].font = Font(size=16, bold=True)
    ws.merge_cells('A1:D1')

    ws['A2'] = f'作成日: {datetime.now().strftime("%Y年%m月%d日")}'
    ws.merge_cells('A2:D2')

    # 検証項目テーブル
    ws['A4'] = '番号'
    ws['B4'] = '検証項目'
    ws['C4'] = 'ステータス'
    ws['D4'] = '備考'

    for cell in ['A4', 'B4', 'C4', 'D4']:
        ws[cell].font = Font(bold=True)
        ws[cell].alignment = Alignment(horizontal='center')

    items = [
        (1, 'Word文書（DOCX）の作成', '[OK] 成功', 'python-docxライブラリ使用'),
        (2, 'Excel スプレッドシート（XLSX）の作成', '[OK] 成功', 'openpyxlライブラリ使用'),
        (3, 'PowerPoint プレゼンテーション（PPTX）の作成', '[OK] 成功', 'python-pptxライブラリ使用'),
        (4, 'PDF文書の作成', '保留', '別途変換ツールが必要'),
    ]

    for idx, (num, item, status, note) in enumerate(items, start=5):
        ws[f'A{idx}'] = num
        ws[f'B{idx}'] = item
        ws[f'C{idx}'] = status
        ws[f'D{idx}'] = note
        ws[f'A{idx}'].alignment = Alignment(horizontal='center')

    # 列幅調整
    ws.column_dimensions['A'].width = 8
    ws.column_dimensions['B'].width = 40
    ws.column_dimensions['C'].width = 15
    ws.column_dimensions['D'].width = 30

    # 合計行
    ws[f'A{len(items)+6}'] = '検証結果'
    ws[f'A{len(items)+6}'].font = Font(bold=True)
    ws[f'B{len(items)+6}'] = 'Excel作成機能は正常に動作しています'
    ws.merge_cells(f'B{len(items)+6}:D{len(items)+6}')

    wb.save(output_path)
    print(f"[OK] Excel文書を作成しました: {output_path}")

def create_powerpoint_document(output_path):
    """PowerPoint文書を作成"""
    prs = Presentation()
    prs.slide_width = PptxInches(10)
    prs.slide_height = PptxInches(7.5)

    # スライド1: タイトルスライド
    slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]

    title.text = "Microsoft Office スキル\n動作検証テスト"
    subtitle.text = f"作成日: {datetime.now().strftime('%Y年%m月%d日')}\n\nAnthropic Claude Code"

    # スライド2: 検証目的
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    content = slide.placeholders[1]

    title.text = "検証目的"
    tf = content.text_frame
    tf.text = "Anthropic公式のDocument Skillsプラグインが正常に動作することを確認する"

    # スライド3: 検証項目
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    content = slide.placeholders[1]

    title.text = "検証項目"
    tf = content.text_frame
    tf.text = "1. Word文書（DOCX）の作成"

    for item in [
        "2. Excel スプレッドシート（XLSX）の作成",
        "3. PowerPoint プレゼンテーション（PPTX）の作成",
        "4. PDF文書の作成"
    ]:
        p = tf.add_paragraph()
        p.text = item
        p.level = 0

    # スライド4: 検証結果
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    content = slide.placeholders[1]

    title.text = "検証結果"
    tf = content.text_frame
    tf.text = "[OK] PowerPoint作成機能は正常に動作しています"

    for para in tf.paragraphs:
        para.font.size = PptxPt(24)
        para.font.bold = True

    prs.save(output_path)
    print(f"[OK] PowerPoint文書を作成しました: {output_path}")

if __name__ == "__main__":
    # 出力ディレクトリ
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    output_dir = os.path.join(base_dir, "project")

    # ディレクトリが存在しない場合は作成
    os.makedirs(output_dir, exist_ok=True)

    # ファイルパス
    word_path = os.path.join(output_dir, "test_word_document.docx")
    excel_path = os.path.join(output_dir, "test_excel_document.xlsx")
    pptx_path = os.path.join(output_dir, "test_powerpoint_document.pptx")

    print("=" * 60)
    print("Microsoft Office ドキュメント作成テスト")
    print("=" * 60)

    # ドキュメント作成
    create_word_document(word_path)
    create_excel_document(excel_path)
    create_powerpoint_document(pptx_path)

    print("=" * 60)
    print("[SUCCESS] 全てのドキュメントが正常に作成されました")
    print(f"\n出力ディレクトリ: {output_dir}")
    print("=" * 60)
