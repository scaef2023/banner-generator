#!/usr/bin/env python3
"""
セットアップスクリプト - .envファイルを対話形式で作成
"""

import os
from pathlib import Path


def setup_env_file():
    """環境変数ファイル(.env)を対話形式で作成"""
    
    print("=" * 60)
    print("🔧 広告バナー自動生成システム - セットアップ")
    print("=" * 60)
    print()
    print("このスクリプトは .env ファイルを作成します。")
    print("APIキーを入力してください。")
    print()
    
    # 既存の.envファイルをチェック
    env_path = Path('.env')
    if env_path.exists():
        print("⚠️  .env ファイルが既に存在します。")
        overwrite = input("上書きしますか？ (y/n): ").strip().lower()
        if overwrite != 'y':
            print("セットアップをキャンセルしました。")
            return
    
    print()
    print("=" * 60)
    print("📝 APIキーの入力")
    print("=" * 60)
    print()
    
    # Anthropic API Key
    print("1. Anthropic API Key (Claude)")
    print("   取得先: https://console.anthropic.com/")
    print()
    anthropic_key = input("APIキーを入力: ").strip()
    
    print()
    
    # Gemini API Key
    print("2. Google Gemini API Key")
    print("   取得先: https://ai.google.dev/")
    print()
    gemini_key = input("APIキーを入力: ").strip()
    
    print()
    
    # モデル設定（オプション）
    print("3. モデル設定（オプション、Enterでデフォルト値を使用）")
    print()
    claude_model = input(f"Claude モデル [claude-sonnet-4-5-20250929]: ").strip()
    if not claude_model:
        claude_model = "claude-sonnet-4-5-20250929"
    
    gemini_model = input(f"Gemini モデル [gemini-2.5-flash-image]: ").strip()
    if not gemini_model:
        gemini_model = "gemini-2.5-flash-image"
    
    # .envファイルを作成
    env_content = f"""# Anthropic API Key (Claude)
ANTHROPIC_API_KEY={anthropic_key}

# Gemini API Key
GEMINI_API_KEY={gemini_key}

# Model Configuration
CLAUDE_MODEL={claude_model}
GEMINI_MODEL={gemini_model}
"""
    
    try:
        with open('.env', 'w') as f:
            f.write(env_content)
        
        print()
        print("=" * 60)
        print("✅ セットアップ完了！")
        print("=" * 60)
        print()
        print(".env ファイルが作成されました。")
        print()
        print("次のステップ:")
        print("  1. python3 main.py を実行")
        print("  2. LP URLを入力してバナーを生成")
        print()
        
    except Exception as e:
        print()
        print(f"❌ エラー: .envファイルの作成に失敗しました")
        print(f"   {str(e)}")
        print()


def check_dependencies():
    """依存パッケージがインストールされているかチェック"""
    
    required_packages = [
        'anthropic',
        'google.genai',
        'requests',
        'bs4',
        'PIL',
        'dotenv'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        package_name = package.split('.')[0]
        try:
            __import__(package_name)
        except ImportError:
            missing_packages.append(package_name)
    
    if missing_packages:
        print()
        print("⚠️  以下のパッケージがインストールされていません:")
        for pkg in missing_packages:
            print(f"   - {pkg}")
        print()
        print("次のコマンドでインストールしてください:")
        print("  python3 -m pip install -r requirements.txt --user")
        print()
        return False
    
    return True


def main():
    """メイン処理"""
    
    # 依存パッケージのチェック
    if not check_dependencies():
        print("依存パッケージをインストールしてから再度実行してください。")
        return
    
    # .envファイルのセットアップ
    setup_env_file()


if __name__ == "__main__":
    main()

