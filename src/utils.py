"""
ユーティリティ関数 - レポート生成など
"""

from pathlib import Path
from datetime import datetime
from typing import Optional


def save_strategy_report(
    strategy: dict,
    lp_url: str,
    platform: str,
    banner_size: dict,
    saved_files: list[str],
    output_path: str
) -> str:
    """
    戦略レポートをMarkdown形式で保存
    
    Args:
        strategy: マーケティング戦略情報
        lp_url: 対象LP URL
        platform: 広告配信媒体
        banner_size: バナーサイズ情報
        saved_files: 生成されたバナーファイルのパス一覧
        output_path: 出力先パス
    
    Returns:
        保存したレポートファイルのパス
    """
    from .config import PLATFORM_NAMES
    
    platform_name = PLATFORM_NAMES.get(platform, platform)
    timestamp = datetime.now()
    
    # レポート内容を生成
    report = f"""# 広告バナー生成レポート

## 生成情報

- **生成日時**: {timestamp.strftime('%Y年%m月%d日 %H:%M:%S')}
- **対象LP URL**: {lp_url}
- **広告配信媒体**: {platform_name}
- **バナーサイズ**: {banner_size['name']} ({banner_size['width']}x{banner_size['height']}px)
- **生成枚数**: {len(saved_files)}枚

---

## ターゲット分析

{strategy.get('target_persona', 'N/A')}

---

## 価値提案

{strategy.get('value_proposition', 'N/A')}

---

## 訴求パターン一覧

"""
    
    # 各訴求パターンの詳細を追加
    for i, appeal in enumerate(strategy.get('appeals', []), 1):
        # 対応するファイル名を取得
        banner_file = None
        if i <= len(saved_files):
            banner_file = Path(saved_files[i-1]).name
        
        report += f"""### {i}. {appeal.get('type', '不明')}

**対応バナーファイル**: `{banner_file or 'N/A'}`

- **キャッチコピー**: {appeal.get('headline', 'N/A')}
- **サブコピー**: {appeal.get('subheadline', 'N/A')}
- **CTA**: {appeal.get('cta', 'N/A')}

**ビジュアルコンセプト**:
{appeal.get('visual_concept', 'N/A')}

**推奨カラースキーム**: {appeal.get('color_scheme', 'N/A')}

---

"""
    
    # 媒体別最適化ポイントを追加
    report += f"""## 媒体別最適化ポイント（{platform_name}）

{strategy.get('platform_tips', 'N/A')}

---

## 生成されたバナー一覧

"""
    
    for i, filepath in enumerate(saved_files, 1):
        filename = Path(filepath).name
        report += f"{i}. `{filename}`\n"
    
    report += f"""
---

*このレポートは広告バナー自動生成システムによって自動生成されました。*
"""
    
    # ファイルに保存
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(report)
    
    return output_path


def format_file_size(size_bytes: int) -> str:
    """ファイルサイズを人間が読みやすい形式に変換"""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.1f}{unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.1f}TB"


def validate_url(url: str) -> bool:
    """URLの形式が正しいかチェック"""
    import re
    url_pattern = re.compile(
        r'^https?://'  # http:// or https://
        r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|'  # domain...
        r'localhost|'  # localhost...
        r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'  # ...or ip
        r'(?::\d+)?'  # optional port
        r'(?:/?|[/?]\S+)$', re.IGNORECASE)
    return url_pattern.match(url) is not None


def print_banner_ascii():
    """起動時のバナー表示"""
    banner = """
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║       🎨  広告バナー自動生成システム  🎨                  ║
║                                                           ║
║         Powered by Claude & Gemini                        ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
"""
    print(banner)


def print_summary(
    lp_url: str,
    platform: str,
    banner_size: dict,
    num_banners: int,
    saved_files: list[str],
    report_path: str,
    elapsed_time: float
):
    """完了サマリーを表示"""
    from .config import PLATFORM_NAMES
    
    platform_name = PLATFORM_NAMES.get(platform, platform)
    
    print("\n" + "="*60)
    print("✅ バナー生成が完了しました！")
    print("="*60)
    print(f"\n📊 生成結果:")
    print(f"   - 対象LP: {lp_url}")
    print(f"   - 媒体: {platform_name}")
    print(f"   - サイズ: {banner_size['name']} ({banner_size['width']}x{banner_size['height']}px)")
    print(f"   - 成功: {len(saved_files)}/{num_banners}枚")
    print(f"   - 処理時間: {elapsed_time:.1f}秒")
    
    print(f"\n📁 出力ファイル:")
    print(f"   - バナー画像: {Path(saved_files[0]).parent if saved_files else 'N/A'}")
    print(f"   - 戦略レポート: {report_path}")
    
    print("\n" + "="*60)
    
    if len(saved_files) < num_banners:
        print(f"⚠️  一部のバナー生成に失敗しました（{num_banners - len(saved_files)}枚）")
        print("   詳細は上記のエラーメッセージを確認してください。")

