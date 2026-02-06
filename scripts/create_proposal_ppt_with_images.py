#!/usr/bin/env python3
"""
提案書PPTXファイル生成スクリプト（画像埋め込み対応）

このスクリプトは、提案書Markdownファイルからpython-pptxを使用してPPTXファイルを生成します。
Geminiで生成された画像を埋め込むことができます。

Usage:
    python scripts/create_proposal_ppt_with_images.py \
        --proposal "project/overview/01_sales/案件名_ご提案書.md" \
        --output "project/overview/01_sales/案件名_ご提案書.pptx" \
        --images "project/overview/01_sales/proposal_ppt/" \
        --detail-level "standard"
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
import argparse
import sys
from pathlib import Path
import re
from datetime import datetime


# ブランドカラー
COLORS = {
    'primary': RGBColor(37, 99, 235),    # #2563EB (Blue)
    'secondary': RGBColor(16, 185, 129), # #10B981 (Green)
    'accent': RGBColor(245, 158, 11),    # #F59E0B (Orange)
    'text': RGBColor(30, 41, 59),        # #1E293B (Dark Gray)
    'gray': RGBColor(148, 163, 184),     # #94A3B8 (Medium Gray)
    'red': RGBColor(239, 68, 68),        # #EF4444 (Red)
}

# フォント設定
FONTS = {
    'title': 'Noto Sans JP',
    'body': 'Noto Sans JP',
}

FONT_SIZES = {
    'title': Pt(32),
    'heading': Pt(24),
    'body': Pt(18),
    'small': Pt(14),
}


def parse_proposal_markdown(proposal_path: Path) -> dict:
    """提案書Markdownを解析してデータ構造化"""
    content = proposal_path.read_text(encoding='utf-8')

    # プロジェクト名を抽出（最初の# 見出し）
    project_match = re.search(r'^#\s+(.+?)\s*$', content, re.MULTILINE)
    project_name = project_match.group(1) if project_match else 'プロジェクト名不明'

    # 顧客名を抽出（「ご提案書」を除く）
    project_name_clean = project_name.replace('ご提案書', '').strip()

    # 日付を抽出（「作成日:」）
    date_match = re.search(r'作成日:\s*(.+)', content)
    date = date_match.group(1).strip() if date_match else datetime.now().strftime('%Y年%m月%d日')

    # 課題を抽出
    challenges = extract_list_section(content, r'##\s+お伺いした課題')

    # 解決方向性を抽出
    solutions = extract_solutions_section(content)

    # 推奨アプローチを抽出
    recommendation = extract_section_content(content, r'##\s+推奨アプローチ')

    # 費用を抽出
    cost = extract_cost_section(content)

    # スケジュールを抽出
    schedule = extract_list_section(content, r'##\s+スケジュール')

    # 補助金を抽出
    subsidy = extract_section_content(content, r'##\s+補助金')

    # 参考情報を抽出
    references = extract_list_section(content, r'##\s+参考情報')

    # 次のステップを抽出
    next_steps = extract_list_section(content, r'##\s+次のステップ')

    return {
        'project_name': project_name_clean,
        'full_title': project_name,
        'date': date,
        'challenges': challenges,
        'solutions': solutions,
        'recommendation': recommendation,
        'cost': cost,
        'schedule': schedule,
        'subsidy': subsidy,
        'references': references,
        'next_steps': next_steps,
    }


def extract_list_section(content: str, section_pattern: str) -> list:
    """セクションから箇条書きリストを抽出"""
    section_match = re.search(
        section_pattern + r'.*?(?=\n##|\Z)',
        content,
        re.DOTALL | re.MULTILINE
    )

    if not section_match:
        return []

    section_content = section_match.group(0)
    items = re.findall(r'^\s*[-*]\s+(.+)', section_content, re.MULTILINE)
    return [item.strip() for item in items]


def extract_section_content(content: str, section_pattern: str) -> str:
    """セクションの内容を抽出（箇条書き以外）"""
    section_match = re.search(
        section_pattern + r'.*?(?=\n##|\Z)',
        content,
        re.DOTALL | re.MULTILINE
    )

    if not section_match:
        return ''

    section_content = section_match.group(0)
    # 見出し行を除去
    lines = section_content.split('\n')[1:]
    return '\n'.join(lines).strip()


def extract_solutions_section(content: str) -> list:
    """解決方向性セクションを抽出"""
    solutions = []

    # 「## 解決方向性」セクションを検索
    solutions_section_match = re.search(
        r'##\s+解決方向性.*?(?=\n##|\Z)',
        content,
        re.DOTALL | re.MULTILINE
    )

    if not solutions_section_match:
        return solutions

    solutions_content = solutions_section_match.group(0)

    # 各方向性（### 方向性A、### 方向性B など）を抽出
    solution_blocks = re.findall(
        r'###\s+(方向性[A-Z].*?)(?=\n###|\n##|\Z)',
        solutions_content,
        re.DOTALL
    )

    for block in solution_blocks:
        # タイトルを抽出
        title_match = re.match(r'(方向性[A-Z].*?)(?:\n|$)', block)
        title = title_match.group(1).strip() if title_match else '方向性不明'

        # メリット・デメリットを抽出
        merits = re.findall(r'メリット.*?^\s*[-*]\s+(.+)', block, re.MULTILINE | re.DOTALL)
        demerits = re.findall(r'デメリット.*?^\s*[-*]\s+(.+)', block, re.MULTILINE | re.DOTALL)

        solutions.append({
            'title': title,
            'merits': [m.strip() for m in merits] if merits else [],
            'demerits': [d.strip() for d in demerits] if demerits else [],
            'description': block[:200]  # 最初の200文字を説明とする
        })

    return solutions


def extract_cost_section(content: str) -> dict:
    """費用セクションを抽出"""
    cost_data = {
        'total': None,
        'breakdown': [],
        'notes': []
    }

    # 「## 費用」セクションを検索
    cost_section_match = re.search(
        r'##\s+費用.*?(?=\n##|\Z)',
        content,
        re.DOTALL | re.MULTILINE
    )

    if not cost_section_match:
        return cost_data

    cost_content = cost_section_match.group(0)

    # 合計金額を抽出（例: 「合計: 300万円〜500万円」）
    total_match = re.search(r'合計[:\s]*(.+)', cost_content)
    if total_match:
        cost_data['total'] = total_match.group(1).strip()

    # 費用内訳を抽出（箇条書き）
    breakdown_items = re.findall(r'^\s*[-*]\s+(.+)', cost_content, re.MULTILINE)
    cost_data['breakdown'] = [item.strip() for item in breakdown_items if item.strip()]

    # 注釈を抽出（「※」で始まる行）
    notes = re.findall(r'^\s*[※＊]\s*(.+)', cost_content, re.MULTILINE)
    cost_data['notes'] = [note.strip() for note in notes if note.strip()]

    return cost_data


def find_images_in_directory(image_dir: Path, project_name: str) -> dict:
    """画像ディレクトリから関連画像を検索"""
    images = {
        'problem': [],
        'solution_a': None,
        'solution_b': None,
        'solution_c': None,
        'flow': None,
    }

    if not image_dir.exists():
        return images

    # プロジェクト名を使って画像を検索
    for img_file in image_dir.glob('*.png'):
        filename = img_file.name

        if 'problem' in filename:
            images['problem'].append(img_file)
        elif 'solution_a' in filename or 'solution_A' in filename:
            images['solution_a'] = img_file
        elif 'solution_b' in filename or 'solution_B' in filename:
            images['solution_b'] = img_file
        elif 'solution_c' in filename or 'solution_C' in filename:
            images['solution_c'] = img_file
        elif 'flow' in filename:
            images['flow'] = img_file

    return images


def set_slide_size(prs: Presentation, aspect_ratio: str = '4:3'):
    """
    スライドサイズをアスペクト比に応じて設定

    Args:
        prs: Presentationオブジェクト
        aspect_ratio: '4:3' または '16:9'
    """
    if aspect_ratio == '16:9':
        prs.slide_width = Inches(10)
        prs.slide_height = Inches(5.625)  # 10 ÷ 16 × 9
    else:  # 4:3 (default)
        prs.slide_width = Inches(10)
        prs.slide_height = Inches(7.5)


def create_pptx_with_images(proposal_data: dict, image_dir: Path, detail_level: str, aspect_ratio: str = '4:3') -> Presentation:
    """提案データと画像からPPTXを生成"""
    prs = Presentation()
    set_slide_size(prs, aspect_ratio)

    # 画像を検索
    images = find_images_in_directory(image_dir, proposal_data['project_name'])

    # 詳細度別のスライド構成
    # ===== 全レベル共通 =====
    add_title_slide(prs, proposal_data, aspect_ratio)

    # ===== 標準版・詳細版のみ =====
    if detail_level in ['standard', 'detailed']:
        add_toc_slide(prs, proposal_data, detail_level, aspect_ratio)

    # ===== 全レベル共通 =====
    add_challenges_slides(prs, proposal_data, images, aspect_ratio)
    add_solutions_slides(prs, proposal_data, images, aspect_ratio)
    add_comparison_slide(prs, proposal_data, aspect_ratio)

    # ===== 標準版・詳細版のみ =====
    if detail_level in ['standard', 'detailed']:
        add_recommendation_slide(prs, proposal_data, images, aspect_ratio)

    # ===== 詳細版のみ =====
    if detail_level == 'detailed':
        add_subsidy_slide(prs, proposal_data, aspect_ratio)

    # ===== 全レベル共通 =====
    add_cost_detail_slide(prs, proposal_data, aspect_ratio)
    add_next_steps_slide(prs, proposal_data, aspect_ratio)

    # ===== 詳細版のみ =====
    if detail_level == 'detailed':
        add_reference_slide(prs, proposal_data, aspect_ratio)

    return prs


def add_title_slide(prs: Presentation, data: dict, aspect_ratio: str = '4:3'):
    """タイトルスライド"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout

    # アスペクト比による縦位置調整
    if aspect_ratio == '16:9':
        title_top = 1.8
        title_height = 1.2
        subtitle_top = 3.2
    else:  # 4:3
        title_top = 2.5
        title_height = 1.5
        subtitle_top = 4.0

    # タイトル
    title_box = slide.shapes.add_textbox(
        Inches(1), Inches(title_top), Inches(8), Inches(title_height)
    )
    title_frame = title_box.text_frame
    title_frame.text = data['full_title']

    title_para = title_frame.paragraphs[0]
    title_para.font.size = FONT_SIZES['title']
    title_para.font.bold = True
    title_para.font.color.rgb = COLORS['primary']
    title_para.alignment = PP_ALIGN.CENTER

    # サブタイトル（日付）
    subtitle_box = slide.shapes.add_textbox(
        Inches(1), Inches(subtitle_top), Inches(8), Inches(1)
    )
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.text = data['date']

    subtitle_para = subtitle_frame.paragraphs[0]
    subtitle_para.font.size = FONT_SIZES['body']
    subtitle_para.font.color.rgb = COLORS['gray']
    subtitle_para.alignment = PP_ALIGN.CENTER


def add_challenges_slides(prs: Presentation, data: dict, images: dict, aspect_ratio: str = '4:3'):
    """課題スライド（画像付き）"""
    if not data['challenges']:
        return

    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout

    # タイトル
    title_box = slide.shapes.add_textbox(
        Inches(0.5), Inches(0.5), Inches(9), Inches(0.8)
    )
    title_frame = title_box.text_frame
    title_frame.text = "お伺いした課題"

    title_para = title_frame.paragraphs[0]
    title_para.font.size = FONT_SIZES['heading']
    title_para.font.bold = True
    title_para.font.color.rgb = COLORS['primary']

    # 課題リスト（左側）
    challenges_box = slide.shapes.add_textbox(
        Inches(0.5), Inches(1.8), Inches(4.5), Inches(5)
    )
    challenges_frame = challenges_box.text_frame
    challenges_frame.word_wrap = True

    for idx, challenge in enumerate(data['challenges'][:5], 1):  # 最大5つ
        p = challenges_frame.add_paragraph() if idx > 1 else challenges_frame.paragraphs[0]
        p.text = f"{idx}. {challenge}"
        p.font.size = FONT_SIZES['body']
        p.font.color.rgb = COLORS['text']
        p.space_after = Pt(12)

    # 画像（右側）
    if images['problem']:
        problem_image = images['problem'][0]
        slide.shapes.add_picture(
            str(problem_image),
            Inches(5.5), Inches(1.8),
            width=Inches(4)
        )


def add_solutions_slides(prs: Presentation, data: dict, images: dict, aspect_ratio: str = '4:3'):
    """解決策スライド（各方向性ごと、画像付き）"""
    if not data['solutions']:
        return

    solution_images = [
        images.get('solution_a'),
        images.get('solution_b'),
        images.get('solution_c'),
    ]

    for idx, solution in enumerate(data['solutions'][:3]):  # 最大3つ
        slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout

        # タイトル
        title_box = slide.shapes.add_textbox(
            Inches(0.5), Inches(0.5), Inches(9), Inches(0.8)
        )
        title_frame = title_box.text_frame
        title_frame.text = solution['title']

        title_para = title_frame.paragraphs[0]
        title_para.font.size = FONT_SIZES['heading']
        title_para.font.bold = True
        title_para.font.color.rgb = COLORS['primary']

        # メリット（左側）
        merits_box = slide.shapes.add_textbox(
            Inches(0.5), Inches(1.8), Inches(4.5), Inches(2.5)
        )
        merits_frame = merits_box.text_frame
        merits_frame.word_wrap = True

        merits_title = merits_frame.paragraphs[0]
        merits_title.text = "メリット"
        merits_title.font.size = Pt(20)
        merits_title.font.bold = True
        merits_title.font.color.rgb = COLORS['secondary']

        for merit in solution['merits'][:3]:  # 最大3つ
            p = merits_frame.add_paragraph()
            p.text = f"• {merit}"
            p.font.size = FONT_SIZES['small']
            p.font.color.rgb = COLORS['text']
            p.space_after = Pt(8)

        # デメリット（左側下）
        demerits_box = slide.shapes.add_textbox(
            Inches(0.5), Inches(4.5), Inches(4.5), Inches(2.5)
        )
        demerits_frame = demerits_box.text_frame
        demerits_frame.word_wrap = True

        demerits_title = demerits_frame.paragraphs[0]
        demerits_title.text = "デメリット"
        demerits_title.font.size = Pt(20)
        demerits_title.font.bold = True
        demerits_title.font.color.rgb = COLORS['red']

        for demerit in solution['demerits'][:3]:  # 最大3つ
            p = demerits_frame.add_paragraph()
            p.text = f"• {demerit}"
            p.font.size = FONT_SIZES['small']
            p.font.color.rgb = COLORS['text']
            p.space_after = Pt(8)

        # 画像（右側）
        solution_image = solution_images[idx] if idx < len(solution_images) else None
        if solution_image and solution_image.exists():
            slide.shapes.add_picture(
                str(solution_image),
                Inches(5.5), Inches(1.8),
                width=Inches(4)
            )


def add_comparison_slide(prs: Presentation, data: dict, aspect_ratio: str = '4:3'):
    """比較表スライド"""
    if len(data['solutions']) < 2:
        return

    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout

    # タイトル
    title_box = slide.shapes.add_textbox(
        Inches(0.5), Inches(0.5), Inches(9), Inches(0.8)
    )
    title_frame = title_box.text_frame
    title_frame.text = "解決方向性の比較"

    title_para = title_frame.paragraphs[0]
    title_para.font.size = FONT_SIZES['heading']
    title_para.font.bold = True
    title_para.font.color.rgb = COLORS['primary']

    # 比較表（簡易版）
    comparison_box = slide.shapes.add_textbox(
        Inches(1), Inches(2), Inches(8), Inches(4.5)
    )
    comparison_frame = comparison_box.text_frame
    comparison_frame.word_wrap = True

    for solution in data['solutions'][:3]:
        p = comparison_frame.add_paragraph()
        p.text = f"【{solution['title']}】"
        p.font.size = Pt(20)
        p.font.bold = True
        p.font.color.rgb = COLORS['primary']
        p.space_after = Pt(8)

        if solution['merits']:
            merit_p = comparison_frame.add_paragraph()
            merit_p.text = f"✓ {solution['merits'][0]}"
            merit_p.font.size = FONT_SIZES['small']
            merit_p.font.color.rgb = COLORS['secondary']
            merit_p.space_after = Pt(16)


def add_next_steps_slide(prs: Presentation, data: dict, aspect_ratio: str = '4:3'):
    """次のステップスライド"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout

    # タイトル
    title_box = slide.shapes.add_textbox(
        Inches(0.5), Inches(0.5), Inches(9), Inches(0.8)
    )
    title_frame = title_box.text_frame
    title_frame.text = "次のステップ"

    title_para = title_frame.paragraphs[0]
    title_para.font.size = FONT_SIZES['heading']
    title_para.font.bold = True
    title_para.font.color.rgb = COLORS['primary']

    # 次のステップリスト
    steps_box = slide.shapes.add_textbox(
        Inches(1.5), Inches(2.5), Inches(7), Inches(4)
    )
    steps_frame = steps_box.text_frame
    steps_frame.word_wrap = True

    if data['next_steps']:
        for idx, step in enumerate(data['next_steps'][:5], 1):
            p = steps_frame.add_paragraph() if idx > 1 else steps_frame.paragraphs[0]
            p.text = f"{idx}. {step}"
            p.font.size = FONT_SIZES['body']
            p.font.color.rgb = COLORS['text']
            p.space_after = Pt(16)
    else:
        # デフォルトのステップ
        default_steps = [
            "本提案内容についてご検討",
            "ご質問・ご不明点のヒアリング",
            "詳細要件定義のお打ち合わせ",
            "お見積もりのご提示",
        ]
        for idx, step in enumerate(default_steps, 1):
            p = steps_frame.add_paragraph() if idx > 1 else steps_frame.paragraphs[0]
            p.text = f"{idx}. {step}"
            p.font.size = FONT_SIZES['body']
            p.font.color.rgb = COLORS['text']
            p.space_after = Pt(16)


def add_toc_slide(prs: Presentation, data: dict, detail_level: str, aspect_ratio: str = '4:3'):
    """目次スライド"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout

    # タイトル
    title_box = slide.shapes.add_textbox(
        Inches(0.5), Inches(0.5), Inches(9), Inches(0.8)
    )
    title_frame = title_box.text_frame
    title_frame.text = "目次"

    title_para = title_frame.paragraphs[0]
    title_para.font.size = FONT_SIZES['heading']
    title_para.font.bold = True
    title_para.font.color.rgb = COLORS['primary']

    # 目次リスト
    toc_box = slide.shapes.add_textbox(
        Inches(2), Inches(2), Inches(6), Inches(4.5)
    )
    toc_frame = toc_box.text_frame
    toc_frame.word_wrap = True

    # 詳細度に応じた目次項目
    toc_items = [
        "お伺いした課題",
        "解決方向性",
        "推奨アプローチ",
        "スケジュール",
        "費用概算",
        "次のステップ",
    ]

    if detail_level == 'detailed':
        toc_items.insert(4, "補助金情報")
        toc_items.insert(6, "参考情報")

    for idx, item in enumerate(toc_items, 1):
        p = toc_frame.add_paragraph() if idx > 1 else toc_frame.paragraphs[0]
        p.text = f"{idx}. {item}"
        p.font.size = FONT_SIZES['body']
        p.font.color.rgb = COLORS['text']
        p.space_after = Pt(16)


def add_cost_detail_slide(prs: Presentation, data: dict, aspect_ratio: str = '4:3'):
    """費用詳細スライド"""
    if not data.get('cost') or not data['cost'].get('total'):
        return

    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout

    # タイトル
    title_box = slide.shapes.add_textbox(
        Inches(0.5), Inches(0.5), Inches(9), Inches(0.8)
    )
    title_frame = title_box.text_frame
    title_frame.text = "費用概算"

    title_para = title_frame.paragraphs[0]
    title_para.font.size = FONT_SIZES['heading']
    title_para.font.bold = True
    title_para.font.color.rgb = COLORS['primary']

    # 合計金額（大きく表示）
    total_box = slide.shapes.add_textbox(
        Inches(2), Inches(1.8), Inches(6), Inches(1)
    )
    total_frame = total_box.text_frame
    total_frame.text = f"合計: {data['cost']['total']}"

    total_para = total_frame.paragraphs[0]
    total_para.font.size = Pt(28)
    total_para.font.bold = True
    total_para.font.color.rgb = COLORS['accent']
    total_para.alignment = PP_ALIGN.CENTER

    # 費用内訳
    if data['cost']['breakdown']:
        breakdown_box = slide.shapes.add_textbox(
            Inches(1.5), Inches(3.2), Inches(7), Inches(2.5)
        )
        breakdown_frame = breakdown_box.text_frame
        breakdown_frame.word_wrap = True

        for idx, item in enumerate(data['cost']['breakdown'][:5], 1):
            p = breakdown_frame.add_paragraph() if idx > 1 else breakdown_frame.paragraphs[0]
            p.text = f"• {item}"
            p.font.size = FONT_SIZES['small']
            p.font.color.rgb = COLORS['text']
            p.space_after = Pt(10)

    # 注釈
    if data['cost']['notes']:
        # 16:9では高さが制限されるため、注釈の位置を調整
        notes_top = 5.0 if aspect_ratio == '16:9' else 6
        notes_box = slide.shapes.add_textbox(
            Inches(1), Inches(notes_top), Inches(8), Inches(1)
        )
        notes_frame = notes_box.text_frame
        notes_frame.word_wrap = True

        for idx, note in enumerate(data['cost']['notes'][:2], 1):
            p = notes_frame.add_paragraph() if idx > 1 else notes_frame.paragraphs[0]
            p.text = f"※ {note}"
            p.font.size = Pt(12)
            p.font.color.rgb = COLORS['gray']
            p.space_after = Pt(6)


def add_subsidy_slide(prs: Presentation, data: dict, aspect_ratio: str = '4:3'):
    """補助金スライド"""
    if not data.get('subsidy'):
        return

    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout

    # タイトル
    title_box = slide.shapes.add_textbox(
        Inches(0.5), Inches(0.5), Inches(9), Inches(0.8)
    )
    title_frame = title_box.text_frame
    title_frame.text = "補助金情報"

    title_para = title_frame.paragraphs[0]
    title_para.font.size = FONT_SIZES['heading']
    title_para.font.bold = True
    title_para.font.color.rgb = COLORS['primary']

    # 補助金の説明
    subsidy_box = slide.shapes.add_textbox(
        Inches(1), Inches(2), Inches(8), Inches(4.5)
    )
    subsidy_frame = subsidy_box.text_frame
    subsidy_frame.word_wrap = True

    # テキストを段落に分割
    subsidy_text = data['subsidy']
    paragraphs = subsidy_text.split('\n\n')

    for idx, para in enumerate(paragraphs[:5], 1):
        p = subsidy_frame.add_paragraph() if idx > 1 else subsidy_frame.paragraphs[0]
        p.text = para.strip()
        p.font.size = FONT_SIZES['small']
        p.font.color.rgb = COLORS['text']
        p.space_after = Pt(16)


def add_recommendation_slide(prs: Presentation, data: dict, images: dict, aspect_ratio: str = '4:3'):
    """推奨アプローチスライド"""
    if not data.get('recommendation'):
        return

    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout

    # タイトル
    title_box = slide.shapes.add_textbox(
        Inches(0.5), Inches(0.5), Inches(9), Inches(0.8)
    )
    title_frame = title_box.text_frame
    title_frame.text = "推奨アプローチ"

    title_para = title_frame.paragraphs[0]
    title_para.font.size = FONT_SIZES['heading']
    title_para.font.bold = True
    title_para.font.color.rgb = COLORS['primary']

    # 推奨アプローチの説明（左側）
    rec_box = slide.shapes.add_textbox(
        Inches(0.5), Inches(1.8), Inches(4.5), Inches(5)
    )
    rec_frame = rec_box.text_frame
    rec_frame.word_wrap = True

    # テキストを段落に分割
    rec_text = data['recommendation']
    paragraphs = rec_text.split('\n\n')

    for idx, para in enumerate(paragraphs[:4], 1):
        p = rec_frame.add_paragraph() if idx > 1 else rec_frame.paragraphs[0]
        p.text = para.strip()
        p.font.size = FONT_SIZES['small']
        p.font.color.rgb = COLORS['text']
        p.space_after = Pt(14)

    # フロー図画像（右側）
    if images.get('flow') and images['flow'].exists():
        slide.shapes.add_picture(
            str(images['flow']),
            Inches(5.5), Inches(1.8),
            width=Inches(4)
        )


def add_reference_slide(prs: Presentation, data: dict, aspect_ratio: str = '4:3'):
    """参考情報スライド"""
    if not data.get('references'):
        return

    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout

    # タイトル
    title_box = slide.shapes.add_textbox(
        Inches(0.5), Inches(0.5), Inches(9), Inches(0.8)
    )
    title_frame = title_box.text_frame
    title_frame.text = "参考情報"

    title_para = title_frame.paragraphs[0]
    title_para.font.size = FONT_SIZES['heading']
    title_para.font.bold = True
    title_para.font.color.rgb = COLORS['primary']

    # 参考情報リスト
    ref_box = slide.shapes.add_textbox(
        Inches(1.5), Inches(2), Inches(7), Inches(4.5)
    )
    ref_frame = ref_box.text_frame
    ref_frame.word_wrap = True

    for idx, ref in enumerate(data['references'][:8], 1):
        p = ref_frame.add_paragraph() if idx > 1 else ref_frame.paragraphs[0]
        p.text = f"• {ref}"
        p.font.size = FONT_SIZES['small']
        p.font.color.rgb = COLORS['text']
        p.space_after = Pt(12)


def main():
    """メイン処理"""
    parser = argparse.ArgumentParser(
        description='提案書Markdownから画像埋め込みPPTXを生成'
    )
    parser.add_argument('--proposal', '-p', required=True,
                        help='提案書Markdownファイルのパス')
    parser.add_argument('--output', '-o', required=True,
                        help='出力PPTXファイルのパス')
    parser.add_argument('--images', '-i', required=True,
                        help='生成画像ディレクトリのパス')
    parser.add_argument('--detail-level', '-d', default='standard',
                        choices=['simple', 'standard', 'detailed'],
                        help='詳細度 (default: standard)')
    parser.add_argument('--aspect-ratio', '-a', default='4:3',
                        choices=['4:3', '16:9'],
                        help='スライドのアスペクト比 (default: 4:3)')

    args = parser.parse_args()

    # パスの検証
    proposal_path = Path(args.proposal)
    if not proposal_path.exists():
        print(f"[ERROR] 提案書ファイルが見つかりません: {args.proposal}")
        sys.exit(1)

    image_dir = Path(args.images)
    if not image_dir.exists():
        print(f"[WARN] 画像ディレクトリが見つかりません: {args.images}")
        print("[INFO] 画像なしでPPTXを生成します")
        image_dir.mkdir(parents=True, exist_ok=True)

    try:
        print("=" * 60)
        print("提案書PPTX生成（完全版）")
        print("=" * 60)
        print(f"詳細度: {args.detail_level}")
        print(f"アスペクト比: {args.aspect_ratio}")
        print(f"入力: {proposal_path.name}")
        print(f"出力: {args.output}")
        print("-" * 60)

        # 提案書を解析
        print(f"\n[1/4] 提案書を解析中...")
        proposal_data = parse_proposal_markdown(proposal_path)
        print(f"      プロジェクト: {proposal_data['project_name']}")
        print(f"      課題: {len(proposal_data['challenges'])}件")
        print(f"      解決策: {len(proposal_data['solutions'])}件")
        print(f"      推奨アプローチ: {'あり' if proposal_data.get('recommendation') else 'なし'}")
        print(f"      費用情報: {'あり' if proposal_data.get('cost', {}).get('total') else 'なし'}")
        print(f"      補助金情報: {'あり' if proposal_data.get('subsidy') else 'なし'}")
        print(f"      参考情報: {len(proposal_data.get('references', []))}件")

        # 画像ディレクトリを確認
        print(f"\n[2/4] 画像を確認中...")
        images = find_images_in_directory(image_dir, proposal_data['project_name'])
        image_count = sum([
            len(images['problem']),
            1 if images['solution_a'] else 0,
            1 if images['solution_b'] else 0,
            1 if images['solution_c'] else 0,
            1 if images['flow'] else 0,
        ])
        print(f"      検出した画像: {image_count}件")
        if image_count == 0:
            print("      [WARN] 画像が見つかりませんでした。テキストのみのスライドを生成します。")

        # PPTX生成
        print(f"\n[3/4] PPTX生成中...")
        prs = create_pptx_with_images(proposal_data, image_dir, args.detail_level, args.aspect_ratio)
        print(f"      生成したスライド: {len(prs.slides)}枚")

        # 詳細度別のスライド枚数目安を表示
        expected_slides = {
            'simple': '5-8枚',
            'standard': '10-15枚',
            'detailed': '15-20枚',
        }
        print(f"      目安: {expected_slides.get(args.detail_level, '不明')} (詳細度: {args.detail_level})")

        # 保存
        print(f"\n[4/4] 保存中...")
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        prs.save(str(output_path))

        print("\n" + "=" * 60)
        print(f"[OK] PPTXファイルを作成しました")
        print(f"[OK] ファイル: {output_path}")
        print(f"[OK] スライド枚数: {len(prs.slides)}枚")
        print("=" * 60)

    except FileNotFoundError as e:
        print(f"\n[ERROR] ファイルが見つかりません: {e}")
        print("[INFO] 提案書ファイルのパスを確認してください")
        sys.exit(1)
    except ValueError as e:
        print(f"\n[ERROR] データ解析エラー: {e}")
        print("[INFO] 提案書のフォーマットを確認してください")
        sys.exit(1)
    except PermissionError as e:
        print(f"\n[ERROR] ファイルアクセスエラー: {e}")
        print("[INFO] ファイルが開かれている場合は閉じてから再実行してください")
        sys.exit(1)
    except Exception as e:
        print(f"\n[ERROR] PPTX生成に失敗しました: {e}")
        print("[INFO] 詳細なエラー情報:")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
