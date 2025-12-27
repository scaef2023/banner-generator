#!/bin/bash
# 広告バナー自動生成システム - 起動スクリプト

cd "$(dirname "$0")"

echo "╔═══════════════════════════════════════════════════════════╗"
echo "║                                                           ║"
echo "║       🎨  広告バナー自動生成システム  🎨                  ║"
echo "║                                                           ║"
echo "╚═══════════════════════════════════════════════════════════╝"
echo ""

# .envファイルの存在チェック
if [ ! -f .env ]; then
    echo "⚠️  .env ファイルが見つかりません。"
    echo ""
    echo "初回セットアップを実行しますか？ (y/n)"
    read -r answer
    if [ "$answer" = "y" ]; then
        python3 setup.py
        echo ""
        echo "セットアップ完了後、再度このスクリプトを実行してください。"
        exit 0
    else
        echo "セットアップをキャンセルしました。"
        echo "手動で .env ファイルを作成するか、python3 setup.py を実行してください。"
        exit 1
    fi
fi

# メインプログラムを実行
python3 main.py

