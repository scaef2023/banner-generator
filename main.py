"""
広告バナー自動生成システム - メインスクリプト

LPのURLを入力すると、マーケティング戦略を策定し、
広告バナーを自動生成するシステムです。
"""

import os
import sys
import time
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv

# srcモジュールをインポート
from src.config import BANNER_SIZES, PLATFORM_NAMES
from src.scraper import scrape_lp
from src.strategy import generate_marketing_strategy
from src.banner_generator import generate_all_banners
from src.utils import (
    save_strategy_report,
    validate_url,
    print_banner_ascii,
    print_summary
)


def get_user_input():
    """ユーザーから入力を受け取る"""
    
    print("\n📝 バナー生成の設定を行います\n")
    
    # 1. LP URL
    while True:
        lp_url = input("🌐 LP URL を入力してください: ").strip()
        if validate_url(lp_url):
            break
        else:
            print("❌ 正しいURL形式で入力してください（例: https://example.com）")
    
    # 2. 広告配信媒体
    print("\n📱 広告配信媒体を選択してください:")
    platforms = list(PLATFORM_NAMES.keys())
    for i, platform in enumerate(platforms, 1):
        print(f"   {i}. {PLATFORM_NAMES[platform]}")
    
    while True:
        try:
            choice = int(input("\n選択（番号を入力）: ").strip())
            if 1 <= choice <= len(platforms):
                platform = platforms[choice - 1]
                break
            else:
                print(f"❌ 1〜{len(platforms)}の番号を入力してください")
        except ValueError:
            print("❌ 数字を入力してください")
    
    # 3. バナーサイズ
    print(f"\n📐 {PLATFORM_NAMES[platform]}のバナーサイズを選択してください:")
    sizes = BANNER_SIZES[platform]
    for i, size in enumerate(sizes, 1):
        print(f"   {i}. {size['name']} ({size['width']}x{size['height']}px)")
    
    while True:
        try:
            choice = int(input("\n選択（番号を入力）: ").strip())
            if 1 <= choice <= len(sizes):
                banner_size = sizes[choice - 1]
                break
            else:
                print(f"❌ 1〜{len(sizes)}の番号を入力してください")
        except ValueError:
            print("❌ 数字を入力してください")
    
    # 4. 生成枚数
    while True:
        try:
            num_str = input("\n🎨 生成枚数（1〜20、デフォルト10）: ").strip()
            if num_str == "":
                num_banners = 10
                break
            num_banners = int(num_str)
            if 1 <= num_banners <= 20:
                break
            else:
                print("❌ 1〜20の範囲で入力してください")
        except ValueError:
            print("❌ 数字を入力してください")
    
    return lp_url, platform, banner_size, num_banners


def main():
    """メイン処理"""
    
    # 環境変数を読み込み
    load_dotenv()
    
    # APIキーのチェック
    if not os.getenv('ANTHROPIC_API_KEY'):
        print("❌ エラー: ANTHROPIC_API_KEYが設定されていません")
        print("   .envファイルを作成し、APIキーを設定してください")
        sys.exit(1)
    
    if not os.getenv('GEMINI_API_KEY'):
        print("❌ エラー: GEMINI_API_KEYが設定されていません")
        print("   .envファイルを作成し、APIキーを設定してください")
        sys.exit(1)
    
    # 起動バナー表示
    print_banner_ascii()
    
    # ユーザー入力を取得
    lp_url, platform, banner_size, num_banners = get_user_input()
    
    # 確認
    print("\n" + "="*60)
    print("📋 設定内容の確認")
    print("="*60)
    print(f"LP URL: {lp_url}")
    print(f"媒体: {PLATFORM_NAMES[platform]}")
    print(f"サイズ: {banner_size['name']} ({banner_size['width']}x{banner_size['height']}px)")
    print(f"生成枚数: {num_banners}枚")
    print("="*60)
    
    confirm = input("\nこの設定で実行しますか？ (y/n): ").strip().lower()
    if confirm != 'y':
        print("キャンセルしました")
        sys.exit(0)
    
    # 処理開始
    start_time = time.time()
    
    try:
        # ステップ1: LP解析
        print("\n" + "="*60)
        print("📊 ステップ1: LP解析")
        print("="*60)
        print(f"🔍 {lp_url} を解析しています...")
        
        lp_content = scrape_lp(lp_url)
        
        print(f"✅ LP解析が完了しました")
        print(f"   - タイトル: {lp_content.get('title', 'N/A')[:50]}...")
        print(f"   - 見出し数: {len(lp_content.get('headings', []))}個")
        print(f"   - 画像数: {len(lp_content.get('images', []))}枚")
        
        # ステップ2: マーケティング戦略策定
        print("\n" + "="*60)
        print("🧠 ステップ2: マーケティング戦略策定")
        print("="*60)
        print(f"💡 Claude APIで{num_banners}パターンの訴求戦略を生成中...")
        print("   （この処理には数十秒かかる場合があります）")
        
        strategy = generate_marketing_strategy(
            lp_content=lp_content,
            platform=platform,
            banner_size=banner_size,
            num_variations=num_banners
        )
        
        print(f"✅ 戦略策定が完了しました")
        print(f"   - ターゲット: {strategy.get('target_persona', 'N/A')[:60]}...")
        print(f"   - 訴求パターン: {len(strategy.get('appeals', []))}種類")
        
        # ステップ3: バナー生成
        print("\n" + "="*60)
        print("🎨 ステップ3: バナー画像生成")
        print("="*60)
        
        output_dir = Path("output/images")
        saved_files = generate_all_banners(
            strategy=strategy,
            width=banner_size['width'],
            height=banner_size['height'],
            lp_content=lp_content,
            output_dir=str(output_dir)
        )
        
        # ステップ4: レポート出力
        print("\n" + "="*60)
        print("📝 ステップ4: レポート出力")
        print("="*60)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        report_path = f"output/reports/strategy_report_{timestamp}.md"
        
        save_strategy_report(
            strategy=strategy,
            lp_url=lp_url,
            platform=platform,
            banner_size=banner_size,
            saved_files=saved_files,
            output_path=report_path
        )
        
        print(f"✅ レポートを保存しました: {report_path}")
        
        # 完了サマリー
        elapsed_time = time.time() - start_time
        print_summary(
            lp_url=lp_url,
            platform=platform,
            banner_size=banner_size,
            num_banners=num_banners,
            saved_files=saved_files,
            report_path=report_path,
            elapsed_time=elapsed_time
        )
        
    except KeyboardInterrupt:
        print("\n\n⚠️  処理が中断されました")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ エラーが発生しました: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()

