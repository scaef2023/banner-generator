"""
マーケティング戦略策定モジュール - Claude APIを使用して訴求戦略を生成
"""

import os
import json
import time
from typing import Optional
from anthropic import Anthropic
from .config import MAX_RETRIES, RETRY_DELAY


def generate_marketing_strategy(
    lp_content: dict,
    platform: str,
    banner_size: dict,
    num_variations: int = 10
) -> dict:
    """
    LP情報をもとにマーケティング戦略と訴求案を生成
    
    Args:
        lp_content: LP解析結果
        platform: 広告配信媒体
        banner_size: バナーサイズ情報
        num_variations: 生成する訴求パターン数
    
    Returns:
        {
            "target_persona": ターゲット分析,
            "value_proposition": 価値提案,
            "appeals": [
                {
                    "id": 1,
                    "type": "機能訴求",
                    "headline": キャッチコピー,
                    "subheadline": サブコピー,
                    "visual_concept": ビジュアルイメージの説明,
                    "color_scheme": 推奨カラー,
                    "cta": CTAテキスト
                },
                ... (10パターン)
            ],
            "platform_tips": 媒体別最適化ポイント
        }
    """
    api_key = os.getenv('ANTHROPIC_API_KEY')
    if not api_key:
        raise Exception("ANTHROPIC_API_KEYが設定されていません。.envファイルを確認してください。")
    
    model = os.getenv('CLAUDE_MODEL', 'claude-sonnet-4-5-20250929')
    
    # プロンプトを構築
    prompt = _build_strategy_prompt(lp_content, platform, banner_size, num_variations)
    
    # Claude APIを呼び出し（リトライ機能付き）
    for attempt in range(MAX_RETRIES):
        try:
            client = Anthropic(api_key=api_key)
            
            message = client.messages.create(
                model=model,
                max_tokens=8000,
                temperature=0.7,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )
            
            # レスポンスからJSON部分を抽出してパース
            response_text = message.content[0].text
            strategy = _parse_strategy_response(response_text)
            
            return strategy
            
        except Exception as e:
            if attempt < MAX_RETRIES - 1:
                print(f"⚠️  Claude API呼び出しに失敗しました（試行 {attempt + 1}/{MAX_RETRIES}）: {str(e)}")
                time.sleep(RETRY_DELAY * (attempt + 1))  # 指数バックオフ
            else:
                raise Exception(f"Claude API呼び出しに失敗しました: {str(e)}")


def _build_strategy_prompt(
    lp_content: dict,
    platform: str,
    banner_size: dict,
    num_variations: int
) -> str:
    """マーケティング戦略生成用のプロンプトを構築"""
    
    from .config import PLATFORM_NAMES
    platform_name = PLATFORM_NAMES.get(platform, platform)
    
    prompt = f"""あなたはプロのマーケティング戦略家です。以下のランディングページの情報をもとに、広告バナーの訴求戦略を設計してください。

# ランディングページ情報

## ページタイトル
{lp_content.get('title', 'N/A')}

## メタディスクリプション
{lp_content.get('meta_description', 'N/A')}

## 主要な見出し
{chr(10).join(['- ' + h for h in lp_content.get('headings', [])[:10]])}

## 本文の抜粋
{lp_content.get('main_text', 'N/A')[:2000]}

## CTA
{lp_content.get('cta_text', 'N/A')}

## 価格情報
{lp_content.get('price', 'N/A')}

## キャンペーン・特典
{lp_content.get('campaign', 'N/A')}

# 広告配信情報

- **配信媒体**: {platform_name}
- **バナーサイズ**: {banner_size['name']} ({banner_size['width']}x{banner_size['height']}px)

# タスク

以下の形式で、{num_variations}パターンの訴求戦略を提案してください：

1. **ターゲット分析**: 想定ペルソナ（年齢、性別、課題、ニーズ）と購買心理の仮説
2. **価値提案**: このLPが提供する核心的な価値
3. **訴求パターン**: {num_variations}種類の異なる訴求軸（機能訴求、感情訴求、価格訴求、限定訴求、比較訴求、証拠訴求、ストーリー訴求など）
4. **媒体別最適化**: {platform_name}の特性に合わせた広告クリエイティブのポイント

# 出力形式

必ず以下のJSON形式で出力してください：

```json
{{
  "target_persona": "ターゲットペルソナの詳細な説明（年齢層、性別、課題、ニーズ、購買心理など）",
  "value_proposition": "このサービス/商品が提供する核心的な価値",
  "appeals": [
    {{
      "id": 1,
      "type": "訴求タイプ（例：機能訴求）",
      "headline": "強力なキャッチコピー（15文字以内推奨）",
      "subheadline": "補足説明やベネフィット（30文字以内推奨）",
      "visual_concept": "バナーに使用するビジュアルイメージの詳細な説明（構図、色調、雰囲気など）",
      "color_scheme": "推奨カラースキーム（例：青系、暖色系、高級感のある黒金など）",
      "cta": "行動を促すCTAテキスト"
    }}
  ],
  "platform_tips": "{platform_name}での広告配信における最適化ポイント（文字サイズ、画像の使い方、ユーザー行動特性など）"
}}
```

**重要**: 
- JSON形式を厳密に守ってください
- appealsは{num_variations}個生成してください
- 各訴求は明確に異なる切り口にしてください
- キャッチコピーは短く印象的に
- ビジュアルコンセプトは具体的に（後で画像生成AIに渡すため）
"""
    
    return prompt


def _parse_strategy_response(response_text: str) -> dict:
    """Claude APIのレスポンスからJSON部分を抽出してパース"""
    
    # JSONブロックを探す（```json ... ``` の形式）
    import re
    json_match = re.search(r'```json\s*(\{.*?\})\s*```', response_text, re.DOTALL)
    
    if json_match:
        json_str = json_match.group(1)
    else:
        # JSONブロックがない場合、{ } で囲まれた部分を探す
        json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
        if json_match:
            json_str = json_match.group(0)
        else:
            raise Exception("レスポンスからJSONを抽出できませんでした")
    
    try:
        strategy = json.loads(json_str)
        
        # 必須フィールドの検証
        required_fields = ['target_persona', 'value_proposition', 'appeals', 'platform_tips']
        for field in required_fields:
            if field not in strategy:
                raise Exception(f"必須フィールド '{field}' が見つかりません")
        
        # appealsの検証
        if not isinstance(strategy['appeals'], list) or len(strategy['appeals']) == 0:
            raise Exception("appealsが空です")
        
        for i, appeal in enumerate(strategy['appeals']):
            required_appeal_fields = ['id', 'type', 'headline', 'subheadline', 'visual_concept', 'color_scheme', 'cta']
            for field in required_appeal_fields:
                if field not in appeal:
                    raise Exception(f"appeal[{i}]に必須フィールド '{field}' が見つかりません")
        
        return strategy
        
    except json.JSONDecodeError as e:
        raise Exception(f"JSONのパースに失敗しました: {str(e)}")

