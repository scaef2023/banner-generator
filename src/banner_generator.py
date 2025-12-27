"""
バナー生成モジュール - Gemini APIを使用してバナー画像を生成
"""

import os
import time
import base64
from pathlib import Path
from datetime import datetime
from google import genai
from google.genai import types
from .config import MAX_RETRIES, RETRY_DELAY
from .prompt_optimizer import PromptOptimizer


def generate_banner(
    appeal: dict,
    width: int,
    height: int,
    lp_content: dict,
    appeal_index: int = 0
) -> bytes:
    """
    1枚のバナー画像を生成
    
    Args:
        appeal: 訴求情報（headline, visual_concept等）
        width: バナー幅
        height: バナー高さ
        lp_content: LP情報（参考用）
        appeal_index: 訴求のインデックス（進捗表示用）
    
    Returns:
        画像のバイナリデータ
    
    Raises:
        Exception: 画像生成に失敗した場合
    """
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key:
        raise Exception("GEMINI_API_KEYが設定されていません。.envファイルを確認してください。")
    
    model_name = os.getenv('GEMINI_MODEL', 'gemini-2.5-flash-image')
    
    # プロンプトを構築
    prompt = _build_banner_prompt(appeal, width, height, lp_content)
    
    # Gemini APIを呼び出し（リトライ機能付き）
    for attempt in range(MAX_RETRIES):
        try:
            client = genai.Client(api_key=api_key)
            
            # 画像生成リクエスト
            response = client.models.generate_images(
                model=model_name,
                prompt=prompt,
                config=types.GenerateImagesConfig(
                    number_of_images=1,
                    aspect_ratio=_calculate_aspect_ratio(width, height),
                    safety_filter_level="block_some",
                    person_generation="allow_adult"
                )
            )
            
            # 画像データを取得
            if response.generated_images and len(response.generated_images) > 0:
                image = response.generated_images[0]
                
                # 画像データをバイナリに変換
                if hasattr(image, 'image') and hasattr(image.image, 'image_bytes'):
                    return image.image.image_bytes
                else:
                    raise Exception("画像データの取得に失敗しました")
            else:
                raise Exception("画像が生成されませんでした")
                
        except Exception as e:
            if attempt < MAX_RETRIES - 1:
                print(f"⚠️  画像生成に失敗しました（試行 {attempt + 1}/{MAX_RETRIES}）: {str(e)}")
                time.sleep(RETRY_DELAY * (attempt + 1))
            else:
                raise Exception(f"画像生成に失敗しました: {str(e)}")


def generate_all_banners(
    strategy: dict,
    width: int,
    height: int,
    lp_content: dict,
    output_dir: str
) -> list[str]:
    """
    全バナーを生成して保存
    
    Args:
        strategy: マーケティング戦略情報
        width: バナー幅
        height: バナー高さ
        lp_content: LP情報
        output_dir: 出力ディレクトリ
    
    Returns:
        保存したファイルパスのリスト
    """
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    saved_files = []
    appeals = strategy.get('appeals', [])
    total = len(appeals)
    
    print(f"\n🎨 バナー生成を開始します（{total}枚）...")
    
    for i, appeal in enumerate(appeals, 1):
        try:
            print(f"   ⏳ 生成中... ({i}/{total}) - {appeal.get('type', '不明')}")
            
            # バナー画像を生成
            image_data = generate_banner(appeal, width, height, lp_content, i)
            
            # ファイル名を生成（番号_訴求タイプ.png）
            appeal_type = appeal.get('type', 'unknown').replace('/', '_')
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"banner_{i:03d}_{appeal_type}.png"
            filepath = output_path / filename
            
            # ファイルに保存
            with open(filepath, 'wb') as f:
                f.write(image_data)
            
            saved_files.append(str(filepath))
            print(f"   ✅ 完了: {filename}")
            
            # API制限を考慮して少し待機
            if i < total:
                time.sleep(1)
            
        except Exception as e:
            print(f"   ❌ エラー ({i}/{total}): {str(e)}")
            # エラーが発生しても続行（部分的成功を許容）
            continue
    
    return saved_files


def _build_banner_prompt(
    appeal: dict,
    width: int,
    height: int,
    lp_content: dict
) -> str:
    """
    バナー画像生成用の最適化されたプロンプトを構築
    
    PromptOptimizerを使用して高品質なバナー生成を実現：
    - 8K品質、ultra HD指定
    - 詳細なレイアウト・タイポグラフィ指示
    - プロフェッショナルデザイン要素
    - ネガティブ要素の回避（blur, pixelation等）
    """
    return PromptOptimizer.build_optimized_prompt(
        appeal=appeal,
        width=width,
        height=height,
        lp_content=lp_content
    )


def _calculate_aspect_ratio(width: int, height: int) -> str:
    """
    幅と高さからアスペクト比を計算
    
    Gemini APIで使用可能なアスペクト比:
    - "1:1" (正方形)
    - "16:9" (横長)
    - "9:16" (縦長)
    - "3:4" (縦長)
    - "4:3" (横長)
    """
    ratio = width / height
    
    if 0.95 <= ratio <= 1.05:
        return "1:1"
    elif ratio >= 1.7:
        return "16:9"
    elif ratio <= 0.6:
        return "9:16"
    elif 1.2 <= ratio <= 1.4:
        return "4:3"
    elif 0.7 <= ratio <= 0.85:
        return "3:4"
    elif ratio > 1.0:
        return "16:9"  # 横長のデフォルト
    else:
        return "9:16"  # 縦長のデフォルト

