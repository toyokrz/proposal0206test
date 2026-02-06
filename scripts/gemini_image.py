#!/usr/bin/env python3
"""
Gemini 3 Pro Image (NanoBanana Pro) を使用した画像生成スクリプト

Usage:
    python scripts/gemini_image.py --prompt "プロンプト" --output "output.png"
    python scripts/gemini_image.py --prompt "プロンプト" --output "output.png" --project "gcp-project-id"
    python scripts/gemini_image.py --prompt-file "prompt.txt" --output "output.png"

Environment Variables:
    GOOGLE_CLOUD_PROJECT: GCPプロジェクトID（--projectで上書き可能）
    GOOGLE_CLOUD_LOCATION: GCPリージョン（デフォルト: us-central1）
    GOOGLE_APPLICATION_CREDENTIALS: サービスアカウントキーのパス
"""

import argparse
import base64
import os
import sys
from pathlib import Path

try:
    from google import genai
    from google.genai import types
except ImportError:
    print("Error: google-genai パッケージがインストールされていません。")
    print("インストール: pip install google-genai")
    sys.exit(1)


def create_client(project: str, location: str) -> genai.Client:
    """Vertex AI クライアントを作成"""
    return genai.Client(
        vertexai=True,
        project=project,
        location=location
    )


def generate_image(
    client: genai.Client,
    prompt: str,
    model: str = "gemini-2.0-flash-exp"
) -> bytes | None:
    """
    Gemini を使用して画像を生成

    Args:
        client: Vertex AI クライアント
        prompt: 画像生成プロンプト
        model: 使用するモデル（デフォルト: gemini-2.0-flash-exp）

    Returns:
        生成された画像のバイナリデータ、または None（失敗時）
    """
    try:
        response = client.models.generate_content(
            model=model,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_modalities=["image", "text"]
            )
        )

        # レスポンスから画像データを抽出
        for part in response.candidates[0].content.parts:
            if hasattr(part, 'inline_data') and part.inline_data:
                if part.inline_data.mime_type.startswith('image/'):
                    return part.inline_data.data

        print("Warning: レスポンスに画像データが含まれていません。")
        return None

    except Exception as e:
        print(f"Error: 画像生成に失敗しました: {e}")
        return None


def save_image(image_data: bytes, output_path: str) -> bool:
    """
    画像をファイルに保存

    Args:
        image_data: 画像のバイナリデータ
        output_path: 出力ファイルパス

    Returns:
        成功した場合 True
    """
    try:
        # 出力ディレクトリを作成
        output_dir = Path(output_path).parent
        output_dir.mkdir(parents=True, exist_ok=True)

        # 画像を保存
        with open(output_path, 'wb') as f:
            f.write(image_data)

        print(f"Success: 画像を保存しました: {output_path}")
        return True

    except Exception as e:
        print(f"Error: 画像の保存に失敗しました: {e}")
        return False


def build_image_prompt(
    base_prompt: str,
    style: str = "professional",
    aspect_ratio: str = "16:9",
    negative_prompt: str | None = None
) -> str:
    """
    画像生成用のプロンプトを構築

    Args:
        base_prompt: 基本プロンプト
        style: スタイル指定
        aspect_ratio: アスペクト比
        negative_prompt: 除外要素

    Returns:
        完成したプロンプト
    """
    prompt_parts = [base_prompt]

    # スタイル指定
    style_mapping = {
        "professional": "Professional business illustration, clean design, modern style.",
        "infographic": "Clean infographic style, flat design, minimalist.",
        "flowchart": "Professional flowchart, connected boxes with arrows, clean layout.",
        "comparison": "Split comparison illustration, clear visual contrast.",
    }

    if style in style_mapping:
        prompt_parts.append(style_mapping[style])

    # アスペクト比
    prompt_parts.append(f"Aspect ratio: {aspect_ratio}")

    # デフォルトの除外要素
    default_negative = "No text, no labels, no watermarks, no realistic human faces."
    prompt_parts.append(negative_prompt or default_negative)

    return "\n".join(prompt_parts)


def main():
    parser = argparse.ArgumentParser(
        description="Gemini 3 Pro Image を使用した画像生成",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    # 基本的な使用方法
    python scripts/gemini_image.py --prompt "A flowchart showing data processing" --output output.png

    # プロンプトファイルを使用
    python scripts/gemini_image.py --prompt-file prompt.txt --output output.png

    # スタイルを指定
    python scripts/gemini_image.py --prompt "Business process" --style infographic --output output.png

    # GCPプロジェクトを指定
    python scripts/gemini_image.py --prompt "..." --output output.png --project my-gcp-project
        """
    )

    # プロンプト指定（相互排他）
    prompt_group = parser.add_mutually_exclusive_group(required=True)
    prompt_group.add_argument(
        "--prompt", "-p",
        type=str,
        help="画像生成プロンプト"
    )
    prompt_group.add_argument(
        "--prompt-file", "-f",
        type=str,
        help="プロンプトを含むファイルのパス"
    )

    # 出力設定
    parser.add_argument(
        "--output", "-o",
        type=str,
        required=True,
        help="出力ファイルパス（.png）"
    )

    # スタイル設定
    parser.add_argument(
        "--style", "-s",
        type=str,
        choices=["professional", "infographic", "flowchart", "comparison"],
        default="professional",
        help="画像スタイル（デフォルト: professional）"
    )

    # アスペクト比
    parser.add_argument(
        "--aspect-ratio", "-a",
        type=str,
        default="16:9",
        help="アスペクト比（デフォルト: 16:9）"
    )

    # GCP設定
    parser.add_argument(
        "--project",
        type=str,
        default=os.environ.get("GOOGLE_CLOUD_PROJECT"),
        help="GCPプロジェクトID（環境変数 GOOGLE_CLOUD_PROJECT でも設定可能）"
    )
    parser.add_argument(
        "--location",
        type=str,
        default=os.environ.get("GOOGLE_CLOUD_LOCATION", "us-central1"),
        help="GCPリージョン（デフォルト: us-central1）"
    )

    # モデル設定
    parser.add_argument(
        "--model",
        type=str,
        default="gemini-2.0-flash-exp",
        help="使用するモデル（デフォルト: gemini-2.0-flash-exp）"
    )

    # デバッグ
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="実際の画像生成を行わず、プロンプトのみ表示"
    )

    args = parser.parse_args()

    # プロジェクトIDの確認
    if not args.project:
        print("Error: GCPプロジェクトIDが指定されていません。")
        print("--project オプションまたは GOOGLE_CLOUD_PROJECT 環境変数で指定してください。")
        sys.exit(1)

    # プロンプトの読み込み
    if args.prompt_file:
        try:
            with open(args.prompt_file, 'r', encoding='utf-8') as f:
                base_prompt = f.read().strip()
        except Exception as e:
            print(f"Error: プロンプトファイルの読み込みに失敗しました: {e}")
            sys.exit(1)
    else:
        base_prompt = args.prompt

    # プロンプトの構築
    full_prompt = build_image_prompt(
        base_prompt=base_prompt,
        style=args.style,
        aspect_ratio=args.aspect_ratio
    )

    print("=" * 60)
    print("Gemini Image Generator")
    print("=" * 60)
    print(f"Project: {args.project}")
    print(f"Location: {args.location}")
    print(f"Model: {args.model}")
    print(f"Style: {args.style}")
    print(f"Output: {args.output}")
    print("-" * 60)
    print("Prompt:")
    print(full_prompt)
    print("=" * 60)

    if args.dry_run:
        print("\n[Dry Run] 画像生成はスキップされました。")
        sys.exit(0)

    # クライアント作成
    print("\nConnecting to Vertex AI...")
    client = create_client(args.project, args.location)

    # 画像生成
    print("Generating image...")
    image_data = generate_image(client, full_prompt, args.model)

    if image_data is None:
        print("Error: 画像生成に失敗しました。")
        sys.exit(1)

    # 画像保存
    if save_image(image_data, args.output):
        print("\nDone!")
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
