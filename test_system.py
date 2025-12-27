#!/usr/bin/env python3
"""
システムテストスクリプト - 各モジュールの動作確認
"""

import sys
from pathlib import Path


def test_imports():
    """必要なモジュールがインポートできるかテスト"""
    print("\n" + "="*60)
    print("📦 モジュールインポートテスト")
    print("="*60)
    
    modules_to_test = [
        ('anthropic', 'Anthropic'),
        ('google.genai', 'Gemini API'),
        ('requests', 'Requests'),
        ('bs4', 'BeautifulSoup4'),
        ('PIL', 'Pillow'),
        ('dotenv', 'python-dotenv'),
    ]
    
    success_count = 0
    for module_name, display_name in modules_to_test:
        try:
            __import__(module_name)
            print(f"✅ {display_name}: OK")
            success_count += 1
        except ImportError as e:
            print(f"❌ {display_name}: インポートエラー - {str(e)}")
    
    print(f"\n結果: {success_count}/{len(modules_to_test)} モジュールがインポート可能")
    return success_count == len(modules_to_test)


def test_project_structure():
    """プロジェクト構造のテスト"""
    print("\n" + "="*60)
    print("📁 プロジェクト構造テスト")
    print("="*60)
    
    required_files = [
        'main.py',
        'setup.py',
        'run.sh',
        'requirements.txt',
        'README.md',
        'src/__init__.py',
        'src/config.py',
        'src/scraper.py',
        'src/strategy.py',
        'src/banner_generator.py',
        'src/utils.py',
    ]
    
    required_dirs = [
        'output/images',
        'output/reports',
    ]
    
    success_count = 0
    
    # ファイルのチェック
    for file in required_files:
        if Path(file).exists():
            print(f"✅ {file}")
            success_count += 1
        else:
            print(f"❌ {file}: 見つかりません")
    
    # ディレクトリのチェック
    for dir_path in required_dirs:
        if Path(dir_path).exists():
            print(f"✅ {dir_path}/")
            success_count += 1
        else:
            print(f"❌ {dir_path}/: 見つかりません")
    
    total = len(required_files) + len(required_dirs)
    print(f"\n結果: {success_count}/{total} ファイル/ディレクトリが存在")
    return success_count == total


def test_syntax():
    """Python構文のテスト"""
    print("\n" + "="*60)
    print("🔍 Python構文テスト")
    print("="*60)
    
    import ast
    
    python_files = [
        'main.py',
        'setup.py',
        'src/__init__.py',
        'src/config.py',
        'src/scraper.py',
        'src/strategy.py',
        'src/banner_generator.py',
        'src/utils.py',
    ]
    
    success_count = 0
    for file in python_files:
        try:
            with open(file, 'r') as f:
                code = f.read()
                ast.parse(code)
            print(f"✅ {file}: 構文OK")
            success_count += 1
        except SyntaxError as e:
            print(f"❌ {file}: 構文エラー - {str(e)}")
        except Exception as e:
            print(f"❌ {file}: エラー - {str(e)}")
    
    print(f"\n結果: {success_count}/{len(python_files)} ファイルが正常")
    return success_count == len(python_files)


def test_config():
    """設定ファイルのテスト"""
    print("\n" + "="*60)
    print("⚙️  設定テスト")
    print("="*60)
    
    try:
        from src.config import BANNER_SIZES, PLATFORM_NAMES
        
        print(f"✅ 媒体数: {len(PLATFORM_NAMES)}種類")
        for platform, name in PLATFORM_NAMES.items():
            sizes = BANNER_SIZES.get(platform, [])
            print(f"   - {name}: {len(sizes)}サイズ")
        
        return True
    except Exception as e:
        print(f"❌ 設定の読み込みエラー: {str(e)}")
        return False


def test_env_file():
    """.envファイルのチェック"""
    print("\n" + "="*60)
    print("🔐 環境変数ファイルチェック")
    print("="*60)
    
    env_path = Path('.env')
    if env_path.exists():
        print("✅ .env ファイルが存在します")
        
        # APIキーが設定されているかチェック
        from dotenv import load_dotenv
        import os
        
        load_dotenv()
        
        anthropic_key = os.getenv('ANTHROPIC_API_KEY')
        gemini_key = os.getenv('GEMINI_API_KEY')
        
        if anthropic_key and anthropic_key != 'your_anthropic_api_key_here':
            print("✅ ANTHROPIC_API_KEY: 設定済み")
        else:
            print("⚠️  ANTHROPIC_API_KEY: 未設定または初期値のまま")
        
        if gemini_key and gemini_key != 'your_gemini_api_key_here':
            print("✅ GEMINI_API_KEY: 設定済み")
        else:
            print("⚠️  GEMINI_API_KEY: 未設定または初期値のまま")
        
        return True
    else:
        print("⚠️  .env ファイルが見つかりません")
        print("   python3 setup.py を実行してセットアップしてください")
        return False


def main():
    """メイン処理"""
    
    print("╔═══════════════════════════════════════════════════════════╗")
    print("║                                                           ║")
    print("║       🧪  システムテスト  🧪                              ║")
    print("║                                                           ║")
    print("╚═══════════════════════════════════════════════════════════╝")
    
    results = []
    
    # 各テストを実行
    results.append(("モジュールインポート", test_imports()))
    results.append(("プロジェクト構造", test_project_structure()))
    results.append(("Python構文", test_syntax()))
    results.append(("設定ファイル", test_config()))
    results.append(("環境変数", test_env_file()))
    
    # 結果サマリー
    print("\n" + "="*60)
    print("📊 テスト結果サマリー")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {test_name}")
    
    print()
    print(f"合計: {passed}/{total} テスト合格")
    
    if passed == total:
        print()
        print("🎉 全てのテストに合格しました！")
        print()
        print("次のステップ:")
        print("  1. .env ファイルが未設定の場合: python3 setup.py")
        print("  2. バナー生成を実行: python3 main.py または ./run.sh")
        print()
        return 0
    else:
        print()
        print("⚠️  一部のテストが失敗しました。")
        print("   上記のエラーを確認して修正してください。")
        print()
        return 1


if __name__ == "__main__":
    sys.exit(main())

