#!/usr/bin/env python3
"""
テストケース1: シンプルなPPTX作成
document-skills動作確認用
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def create_test_presentation():
    """テストプレゼンテーションを作成"""

    # プレゼンテーションオブジェクトを作成
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)  # 4:3アスペクト比

    # ブランドカラー
    PRIMARY_COLOR = RGBColor(37, 99, 235)  # #2563EB（青）
    SECONDARY_COLOR = RGBColor(16, 185, 129)  # #10B981（緑）

    # スライド1: タイトルスライド
    slide1 = prs.slides.add_slide(prs.slide_layouts[6])  # 空白レイアウト

    # タイトル
    title_box = slide1.shapes.add_textbox(
        Inches(1), Inches(2.5), Inches(8), Inches(1)
    )
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = "テスト提案書"
    title_para.font.size = Pt(44)
    title_para.font.bold = True
    title_para.font.color.rgb = PRIMARY_COLOR
    title_para.alignment = PP_ALIGN.CENTER

    # サブタイトル
    subtitle_box = slide1.shapes.add_textbox(
        Inches(1), Inches(4), Inches(8), Inches(0.5)
    )
    subtitle_frame = subtitle_box.text_frame
    subtitle_para = subtitle_frame.paragraphs[0]
    subtitle_para.text = "document-skills動作確認テスト"
    subtitle_para.font.size = Pt(20)
    subtitle_para.alignment = PP_ALIGN.CENTER

    # スライド2: 課題スライド
    slide2 = prs.slides.add_slide(prs.slide_layouts[6])

    # タイトル
    title_box2 = slide2.shapes.add_textbox(
        Inches(0.5), Inches(0.5), Inches(9), Inches(0.8)
    )
    title_frame2 = title_box2.text_frame
    title_para2 = title_frame2.paragraphs[0]
    title_para2.text = "現状の課題"
    title_para2.font.size = Pt(36)
    title_para2.font.bold = True
    title_para2.font.color.rgb = PRIMARY_COLOR

    # 課題リスト
    content_box2 = slide2.shapes.add_textbox(
        Inches(1.5), Inches(2), Inches(7), Inches(4)
    )
    content_frame2 = content_box2.text_frame

    issues = [
        "業務が煩雑",
        "情報共有が困難",
        "属人化のリスク"
    ]

    for i, issue in enumerate(issues):
        if i > 0:
            content_frame2.add_paragraph()
        para = content_frame2.paragraphs[i]
        para.text = f"• {issue}"
        para.font.size = Pt(28)
        para.space_before = Pt(12)
        para.space_after = Pt(12)

    # スライド3: 解決策スライド
    slide3 = prs.slides.add_slide(prs.slide_layouts[6])

    # タイトル
    title_box3 = slide3.shapes.add_textbox(
        Inches(0.5), Inches(0.5), Inches(9), Inches(0.8)
    )
    title_frame3 = title_box3.text_frame
    title_para3 = title_frame3.paragraphs[0]
    title_para3.text = "解決のアイデア"
    title_para3.font.size = Pt(36)
    title_para3.font.bold = True
    title_para3.font.color.rgb = SECONDARY_COLOR

    # 解決策リスト
    content_box3 = slide3.shapes.add_textbox(
        Inches(1.5), Inches(2), Inches(7), Inches(4)
    )
    content_frame3 = content_box3.text_frame

    solutions = [
        "システム化による効率化",
        "クラウド基盤で情報共有",
        "マニュアル整備"
    ]

    for i, solution in enumerate(solutions):
        if i > 0:
            content_frame3.add_paragraph()
        para = content_frame3.paragraphs[i]
        para.text = f"• {solution}"
        para.font.size = Pt(28)
        para.space_before = Pt(12)
        para.space_after = Pt(12)

    # スライド4: まとめスライド
    slide4 = prs.slides.add_slide(prs.slide_layouts[6])

    # タイトル
    title_box4 = slide4.shapes.add_textbox(
        Inches(0.5), Inches(0.5), Inches(9), Inches(0.8)
    )
    title_frame4 = title_box4.text_frame
    title_para4 = title_frame4.paragraphs[0]
    title_para4.text = "次のステップ"
    title_para4.font.size = Pt(36)
    title_para4.font.bold = True
    title_para4.font.color.rgb = PRIMARY_COLOR

    # ネクストステップ
    content_box4 = slide4.shapes.add_textbox(
        Inches(2), Inches(3), Inches(6), Inches(2)
    )
    content_frame4 = content_box4.text_frame
    content_para4 = content_frame4.paragraphs[0]
    content_para4.text = "詳細なヒアリングを実施し、\n具体的な提案書を作成いたします。"
    content_para4.font.size = Pt(24)
    content_para4.alignment = PP_ALIGN.CENTER

    # ファイル保存
    output_path = "project/test_presentation.pptx"
    prs.save(output_path)
    print(f"[OK] テストプレゼンテーションを作成しました: {output_path}")
    print(f"[OK] スライド数: {len(prs.slides)}")
    print(f"[OK] アスペクト比: 4:3 (10 x 7.5 inches)")

    return output_path

if __name__ == "__main__":
    create_test_presentation()
