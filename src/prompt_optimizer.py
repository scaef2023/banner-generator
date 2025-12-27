"""
プロンプト最適化モジュール - Nano Bananaで高品質なバナーを生成するための最適化
"""

from typing import Dict, List


class PromptOptimizer:
    """
    Gemini Nano Bananaのプロンプト最適化クラス
    
    画像生成AIで高品質な出力を得るためのベストプラクティス：
    1. 具体的な品質キーワードの使用（HD, sharp, professional等）
    2. 詳細なレイアウトとデザイン指示
    3. カラーパレットの明確な指定
    4. タイポグラフィの詳細指定
    5. ネガティブ要素の回避指示
    """
    
    # 品質向上のための必須キーワード
    QUALITY_KEYWORDS = [
        "ultra high resolution",
        "8K quality",
        "professional photography",
        "sharp and crisp",
        "crystal clear",
        "studio lighting",
        "commercial grade",
        "advertising quality",
        "pristine details",
        "ultra-detailed"
    ]
    
    # デザインスタイルの詳細指定
    DESIGN_STYLES = {
        "modern": "modern minimalist design, clean lines, contemporary aesthetic, geometric shapes",
        "professional": "corporate professional style, business-grade design, polished and refined",
        "luxury": "premium luxury design, elegant sophistication, high-end aesthetic, refined details",
        "vibrant": "vibrant and energetic, bold colors, dynamic composition, eye-catching visual",
        "clean": "clean and minimal, plenty of whitespace, uncluttered layout, focused design"
    }
    
    # バナー特有の最適化要素
    BANNER_SPECIFICS = [
        "perfect grid alignment",
        "balanced composition",
        "professional typography hierarchy",
        "optimal text-to-image ratio",
        "strategic use of whitespace",
        "strong visual hierarchy",
        "clear focal point",
        "professional color theory application"
    ]
    
    # 避けるべき要素（品質低下の原因）
    NEGATIVE_ELEMENTS = [
        "no blur",
        "no pixelation",
        "no noise",
        "no compression artifacts",
        "no amateur design",
        "no cluttered layout",
        "no poor contrast",
        "no illegible text"
    ]
    
    @staticmethod
    def build_optimized_prompt(
        appeal: Dict,
        width: int,
        height: int,
        lp_content: Dict
    ) -> str:
        """
        最適化されたプロンプトを構築
        
        Args:
            appeal: 訴求情報
            width: バナー幅
            height: バナー高さ
            lp_content: LP情報
        
        Returns:
            最適化されたプロンプト文字列
        """
        headline = appeal.get('headline', '')
        subheadline = appeal.get('subheadline', '')
        visual_concept = appeal.get('visual_concept', '')
        color_scheme = appeal.get('color_scheme', '')
        cta = appeal.get('cta', '')
        product_name = lp_content.get('title', '')
        
        # アスペクト比に基づくレイアウト最適化
        layout_style = PromptOptimizer._determine_layout_style(width, height)
        
        # カラースキームの詳細化
        detailed_colors = PromptOptimizer._enhance_color_scheme(color_scheme)
        
        # デザインスタイルの選択
        design_style = PromptOptimizer._select_design_style(appeal.get('type', ''))
        
        # プロンプトを構築
        prompt = f"""Create an ultra-high quality professional advertising banner.

TECHNICAL SPECIFICATIONS:
- Resolution: {width}x{height} pixels, 8K quality, ultra HD
- Format: Professional digital advertising banner
- Quality: Crystal clear, sharp, pristine, no blur, no pixelation
- Rendering: Studio-grade lighting, commercial photography quality

LAYOUT STRUCTURE:
{layout_style}
- Professional grid system with perfect alignment
- Strategic whitespace for visual breathing room
- Clear visual hierarchy with defined focal points
- Balanced composition following rule of thirds

TYPOGRAPHY & TEXT:
- Main Headline (Japanese): "{headline}"
  → Large, bold, high-impact font, maximum readability
  → Professional kerning and spacing
  → Strong contrast against background
  
- Sub-headline (Japanese): "{subheadline}"
  → Supporting text, clear hierarchy below main headline
  → Complementary font weight and size
  
- Call-to-Action: "{cta}"
  → Prominent CTA button or text element
  → High contrast, immediately noticeable
  → Professional button design with proper padding

VISUAL CONCEPT:
{visual_concept}
- Executed with commercial photography quality
- Professional lighting and composition
- Ultra-detailed and sharp rendering

COLOR SCHEME:
{detailed_colors}
- Professional color theory application
- Strong contrast between elements
- Cohesive and harmonious palette
- Brand-appropriate color psychology

DESIGN STYLE:
{design_style}
- {', '.join(PromptOptimizer.BANNER_SPECIFICS[:4])}

QUALITY REQUIREMENTS:
- {', '.join(PromptOptimizer.QUALITY_KEYWORDS[:5])}
- Professional advertising standard
- Print-ready quality even for digital use
- Every element perfectly crisp and clear

BRANDING:
- Product/Service: {product_name}
- Professional brand presentation
- Cohesive visual identity

CRITICAL REQUIREMENTS:
- {', '.join(PromptOptimizer.NEGATIVE_ELEMENTS)}
- Ensure all text is perfectly legible
- Maintain professional commercial quality throughout
- Create immediate visual impact

Generate a professional advertising banner that meets the highest commercial standards, with crystal clear quality, perfect composition, and maximum visual impact."""
        
        return prompt
    
    @staticmethod
    def _determine_layout_style(width: int, height: int) -> str:
        """アスペクト比に基づいて最適なレイアウトスタイルを決定"""
        ratio = width / height
        
        if 0.95 <= ratio <= 1.05:
            # 正方形
            return """- Square format (1:1)
- Centered composition with balanced elements
- Circular or symmetrical layout patterns work best
- Equal weight distribution across the canvas"""
        elif ratio >= 1.5:
            # 横長
            return """- Horizontal landscape format
- Left-to-right reading flow
- Visual elements on left, text on right (or vice versa)
- Wide format allows for expansive imagery"""
        else:
            # 縦長
            return """- Vertical portrait format
- Top-to-bottom visual hierarchy
- Header area for main visual, middle for headline, bottom for CTA
- Vertical stacking of elements"""
    
    @staticmethod
    def _enhance_color_scheme(color_scheme: str) -> str:
        """カラースキームを詳細化"""
        if not color_scheme:
            return "Modern professional color palette with high contrast"
        
        # カラー関連キーワードを強化
        enhancements = {
            "青": "professional blue tones (HEX: #0066CC range), corporate and trustworthy",
            "赤": "bold red accents (HEX: #E60000 range), energetic and attention-grabbing",
            "緑": "fresh green hues (HEX: #00AA00 range), growth and vitality",
            "黄": "vibrant yellow highlights (HEX: #FFD700 range), optimistic and bright",
            "黒": "sophisticated black and dark grays (HEX: #1a1a1a), premium and elegant",
            "白": "clean white and light neutrals (HEX: #FFFFFF), minimal and modern",
            "オレンジ": "warm orange tones (HEX: #FF8800 range), friendly and energetic",
            "紫": "refined purple shades (HEX: #8800CC range), creative and luxurious"
        }
        
        enhanced = color_scheme
        for color_jp, color_detail in enhancements.items():
            if color_jp in color_scheme:
                enhanced += f"\n- {color_detail}"
        
        return enhanced + "\n- Professional color harmony and balance\n- High contrast for readability"
    
    @staticmethod
    def _select_design_style(appeal_type: str) -> str:
        """訴求タイプに基づいてデザインスタイルを選択"""
        style_mapping = {
            "機能": "professional",
            "感情": "vibrant",
            "価格": "clean",
            "限定": "luxury",
            "比較": "modern",
            "証拠": "professional",
            "ストーリー": "vibrant",
            "緊急": "vibrant",
            "信頼": "professional",
            "ベネフィット": "modern"
        }
        
        for key, style in style_mapping.items():
            if key in appeal_type:
                return PromptOptimizer.DESIGN_STYLES[style]
        
        return PromptOptimizer.DESIGN_STYLES["modern"]
    
    @staticmethod
    def get_quality_tips() -> List[str]:
        """品質向上のためのTips一覧を取得"""
        return [
            "解像度キーワード: 8K, ultra HD, crystal clear を必ず含める",
            "プロフェッショナル指定: commercial grade, studio quality を明記",
            "ネガティブ要素: no blur, no pixelation で低品質を回避",
            "具体的な数値: HEXカラー、ピクセルサイズなど数値を明示",
            "レイアウト構造: グリッド、余白、階層を詳細に指示",
            "コントラスト重視: 背景とテキストの明確な対比を指示",
            "タイポグラフィ: フォントサイズ、weight、間隔を具体的に",
            "照明指定: studio lighting, professional photography で品質向上"
        ]

