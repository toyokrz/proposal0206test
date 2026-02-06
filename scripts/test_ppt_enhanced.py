#!/usr/bin/env python3
"""
テストケース1（改善版）: デザイン性の高いPPTX作成
- グラデーション背景
- カラフルなアクセントボックス
- アイコン風の装飾
- プロフェッショナルなレイアウト
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def add_gradient_background(slide, color1, color2):
    """スライドにグラデーション背景を追加"""
    background = slide.background
    fill = background.fill
    fill.gradient()
    fill.gradient_angle = 90.0

    # グラデーションストップを設定
    fill.gradient_stops[0].color.rgb = color1
    fill.gradient_stops[1].color.rgb = color2

def add_accent_box(slide, left, top, width, height, color, text, font_size=24):
    """アクセントボックスを追加"""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        left, top, width, height
    )

    # ボックスのスタイル
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.color.rgb = RGBColor(255, 255, 255)
    shape.line.width = Pt(2)

    # テキスト
    text_frame = shape.text_frame
    text_frame.text = text
    text_frame.paragraphs[0].font.size = Pt(font_size)
    text_frame.paragraphs[0].font.bold = True
    text_frame.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
    text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    # 垂直方向の中央揃え
    text_frame.vertical_anchor = 1  # Middle

    return shape

def add_icon_circle(slide, left, top, size, color, number):
    """アイコン風の円を追加"""
    circle = slide.shapes.add_shape(
        MSO_SHAPE.OVAL,
        left, top, size, size
    )

    # 円のスタイル
    circle.fill.solid()
    circle.fill.fore_color.rgb = color
    circle.line.color.rgb = RGBColor(255, 255, 255)
    circle.line.width = Pt(3)

    # 番号
    text_frame = circle.text_frame
    text_frame.text = str(number)
    text_frame.paragraphs[0].font.size = Pt(32)
    text_frame.paragraphs[0].font.bold = True
    text_frame.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
    text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    # 垂直方向の中央揃え
    text_frame.vertical_anchor = 1

    return circle

def create_enhanced_presentation():
    """デザイン性の高いプレゼンテーションを作成"""

    # プレゼンテーションオブジェクトを作成
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)  # 4:3アスペクト比

    # カラーパレット
    PRIMARY_COLOR = RGBColor(37, 99, 235)  # #2563EB（青）
    SECONDARY_COLOR = RGBColor(16, 185, 129)  # #10B981（緑）
    ACCENT_COLOR = RGBColor(245, 158, 11)  # #F59E0B（オレンジ）
    DARK_BLUE = RGBColor(30, 58, 138)  # 濃い青
    LIGHT_BLUE = RGBColor(191, 219, 254)  # 薄い青
    WHITE = RGBColor(255, 255, 255)
    GRAY = RGBColor(107, 114, 128)

    # ==========================================
    # スライド1: タイトルスライド（グラデーション背景）
    # ==========================================
    slide1 = prs.slides.add_slide(prs.slide_layouts[6])

    # グラデーション背景
    add_gradient_background(slide1, PRIMARY_COLOR, DARK_BLUE)

    # メインタイトル
    title_box = slide1.shapes.add_textbox(
        Inches(1), Inches(2), Inches(8), Inches(1.5)
    )
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = "テスト提案書"
    title_para.font.size = Pt(54)
    title_para.font.bold = True
    title_para.font.color.rgb = WHITE
    title_para.alignment = PP_ALIGN.CENTER

    # サブタイトル（アクセントボックス）
    add_accent_box(
        slide1,
        Inches(2.5), Inches(4.5), Inches(5), Inches(0.8),
        ACCENT_COLOR,
        "デザイン改善版",
        20
    )

    # 日付
    date_box = slide1.shapes.add_textbox(
        Inches(1), Inches(6), Inches(8), Inches(0.5)
    )
    date_frame = date_box.text_frame
    date_para = date_frame.paragraphs[0]
    date_para.text = "2026年2月"
    date_para.font.size = Pt(16)
    date_para.font.color.rgb = LIGHT_BLUE
    date_para.alignment = PP_ALIGN.CENTER

    # ==========================================
    # スライド2: 課題スライド（アイコン付き）
    # ==========================================
    slide2 = prs.slides.add_slide(prs.slide_layouts[6])

    # 背景色
    background2 = slide2.background
    fill2 = background2.fill
    fill2.solid()
    fill2.fore_color.rgb = RGBColor(249, 250, 251)  # 薄いグレー

    # ヘッダーバー
    header_bar = slide2.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0), Inches(0), Inches(10), Inches(1.2)
    )
    header_bar.fill.solid()
    header_bar.fill.fore_color.rgb = PRIMARY_COLOR
    header_bar.line.fill.background()

    # タイトル（ヘッダーバー内）
    title_box2 = slide2.shapes.add_textbox(
        Inches(0.5), Inches(0.3), Inches(9), Inches(0.6)
    )
    title_frame2 = title_box2.text_frame
    title_para2 = title_frame2.paragraphs[0]
    title_para2.text = "現状の課題"
    title_para2.font.size = Pt(40)
    title_para2.font.bold = True
    title_para2.font.color.rgb = WHITE

    # 課題（アイコン付きボックス）
    issues = [
        "業務が煩雑",
        "情報共有が困難",
        "属人化のリスク"
    ]

    colors = [PRIMARY_COLOR, SECONDARY_COLOR, ACCENT_COLOR]

    for i, (issue, color) in enumerate(zip(issues, colors)):
        y_pos = 2.2 + i * 1.5

        # アイコン（円）
        add_icon_circle(
            slide2,
            Inches(1), Inches(y_pos), Inches(0.6),
            color, i + 1
        )

        # 課題ボックス
        issue_box = slide2.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(2), Inches(y_pos), Inches(7), Inches(0.8)
        )
        issue_box.fill.solid()
        issue_box.fill.fore_color.rgb = WHITE
        issue_box.line.color.rgb = color
        issue_box.line.width = Pt(3)
        issue_box.shadow.inherit = False

        # 課題テキスト
        text_frame = issue_box.text_frame
        text_frame.text = issue
        text_frame.paragraphs[0].font.size = Pt(24)
        text_frame.paragraphs[0].font.bold = True
        text_frame.paragraphs[0].font.color.rgb = GRAY
        text_frame.vertical_anchor = 1

    # ==========================================
    # スライド3: 解決策スライド（2カラムレイアウト）
    # ==========================================
    slide3 = prs.slides.add_slide(prs.slide_layouts[6])

    # 背景色
    background3 = slide3.background
    fill3 = background3.fill
    fill3.solid()
    fill3.fore_color.rgb = RGBColor(249, 250, 251)

    # ヘッダーバー
    header_bar3 = slide3.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0), Inches(0), Inches(10), Inches(1.2)
    )
    header_bar3.fill.solid()
    header_bar3.fill.fore_color.rgb = SECONDARY_COLOR
    header_bar3.line.fill.background()

    # タイトル
    title_box3 = slide3.shapes.add_textbox(
        Inches(0.5), Inches(0.3), Inches(9), Inches(0.6)
    )
    title_frame3 = title_box3.text_frame
    title_para3 = title_frame3.paragraphs[0]
    title_para3.text = "解決のアイデア"
    title_para3.font.size = Pt(40)
    title_para3.font.bold = True
    title_para3.font.color.rgb = WHITE

    # 解決策（カード形式）
    solutions = [
        ("システム化", "業務の効率化"),
        ("クラウド基盤", "情報共有の促進"),
        ("マニュアル整備", "標準化の実現")
    ]

    for i, (title, desc) in enumerate(solutions):
        x_pos = 0.8 + i * 3

        # カード
        card = slide3.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(x_pos), Inches(2.5), Inches(2.8), Inches(3)
        )
        card.fill.solid()
        card.fill.fore_color.rgb = WHITE
        card.line.color.rgb = SECONDARY_COLOR
        card.line.width = Pt(2)
        card.shadow.inherit = False

        # アイコン（円）
        icon = slide3.shapes.add_shape(
            MSO_SHAPE.OVAL,
            Inches(x_pos + 0.9), Inches(2.8), Inches(1), Inches(1)
        )
        icon.fill.solid()
        icon.fill.fore_color.rgb = SECONDARY_COLOR
        icon.line.fill.background()

        # アイコン内のテキスト
        icon_text = icon.text_frame
        icon_text.text = str(i + 1)
        icon_text.paragraphs[0].font.size = Pt(32)
        icon_text.paragraphs[0].font.bold = True
        icon_text.paragraphs[0].font.color.rgb = WHITE
        icon_text.paragraphs[0].alignment = PP_ALIGN.CENTER
        icon_text.vertical_anchor = 1

        # タイトル
        title_text = slide3.shapes.add_textbox(
            Inches(x_pos + 0.2), Inches(4), Inches(2.4), Inches(0.5)
        )
        title_para = title_text.text_frame.paragraphs[0]
        title_para.text = title
        title_para.font.size = Pt(22)
        title_para.font.bold = True
        title_para.font.color.rgb = DARK_BLUE
        title_para.alignment = PP_ALIGN.CENTER

        # 説明
        desc_text = slide3.shapes.add_textbox(
            Inches(x_pos + 0.2), Inches(4.6), Inches(2.4), Inches(0.7)
        )
        desc_para = desc_text.text_frame.paragraphs[0]
        desc_para.text = desc
        desc_para.font.size = Pt(16)
        desc_para.font.color.rgb = GRAY
        desc_para.alignment = PP_ALIGN.CENTER

    # ==========================================
    # スライド4: まとめスライド（コールトゥアクション）
    # ==========================================
    slide4 = prs.slides.add_slide(prs.slide_layouts[6])

    # グラデーション背景
    add_gradient_background(slide4, SECONDARY_COLOR, DARK_BLUE)

    # タイトル
    title_box4 = slide4.shapes.add_textbox(
        Inches(1), Inches(1.5), Inches(8), Inches(1)
    )
    title_frame4 = title_box4.text_frame
    title_para4 = title_frame4.paragraphs[0]
    title_para4.text = "次のステップ"
    title_para4.font.size = Pt(44)
    title_para4.font.bold = True
    title_para4.font.color.rgb = WHITE
    title_para4.alignment = PP_ALIGN.CENTER

    # コンテンツボックス
    content_box4 = slide4.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(1.5), Inches(3), Inches(7), Inches(2.5)
    )
    content_box4.fill.solid()
    content_box4.fill.fore_color.rgb = WHITE
    content_box4.line.fill.background()

    # テキスト
    text_frame4 = content_box4.text_frame
    text_frame4.margin_top = Inches(0.3)
    text_frame4.margin_left = Inches(0.3)
    text_frame4.margin_right = Inches(0.3)

    para1 = text_frame4.paragraphs[0]
    para1.text = "詳細なヒアリングを実施し、"
    para1.font.size = Pt(24)
    para1.font.color.rgb = DARK_BLUE
    para1.alignment = PP_ALIGN.CENTER
    para1.space_after = Pt(12)

    para2 = text_frame4.add_paragraph()
    para2.text = "具体的な提案書を作成いたします。"
    para2.font.size = Pt(24)
    para2.font.color.rgb = DARK_BLUE
    para2.alignment = PP_ALIGN.CENTER
    para2.space_after = Pt(24)

    para3 = text_frame4.add_paragraph()
    para3.text = "お気軽にご相談ください。"
    para3.font.size = Pt(20)
    para3.font.bold = True
    para3.font.color.rgb = SECONDARY_COLOR
    para3.alignment = PP_ALIGN.CENTER

    # ファイル保存
    output_path = "project/test_presentation_enhanced.pptx"
    prs.save(output_path)
    print(f"[OK] デザイン改善版プレゼンテーションを作成しました: {output_path}")
    print(f"[OK] スライド数: {len(prs.slides)}")
    print(f"[OK] 改善点:")
    print(f"     - グラデーション背景")
    print(f"     - カラフルなアクセントボックス")
    print(f"     - アイコン風の装飾")
    print(f"     - カード形式のレイアウト")

    return output_path

if __name__ == "__main__":
    create_enhanced_presentation()
