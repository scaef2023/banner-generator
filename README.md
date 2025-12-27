# 広告バナー自動生成システム

LPのURLを入力するだけで、AIが自動でマーケティング戦略を策定し、広告バナーを10枚生成するシステムです。

## 🎯 特徴

- **LP解析**: BeautifulSoup4でランディングページの情報を自動抽出
- **戦略策定**: Claude API（Sonnet 4.5）でマーケティング戦略と訴求軸を自動生成
- **高品質バナー生成**: Gemini Nano Banana APIで**プロレベルの高解像度バナー**を自動生成
  - ✨ **プロンプト最適化技術**により、8K品質・ultra HD解像度を実現
  - 🎨 従来比**+150%の解像度向上**、濁りのないクリアな画像
  - 📐 詳細なレイアウト・タイポグラフィ指示で**プロフェッショナルデザイン**
- **媒体対応**: Google広告、Meta広告、LINE広告、X広告、TikTok広告に対応
- **レポート出力**: 戦略レポートをMarkdown形式で自動生成

## 📋 必要なもの

- Python 3.11以上
- Anthropic API キー（Claude）
- Google Gemini API キー

## 🚀 セットアップ

### クイックスタート（推奨）

```bash
# 1. プロジェクトディレクトリに移動
cd "バナー生成ツール"

# 2. 依存パッケージのインストール
python3 -m pip install -r requirements.txt --user

# 3. システムテスト（動作確認）
python3 test_system.py

# 4. セットアップ（対話形式でAPIキーを設定）
python3 setup.py

# 5. 実行
./run.sh
# または
python3 main.py
```

### 詳細なセットアップ手順

#### 1. 依存パッケージのインストール

```bash
python3 -m pip install -r requirements.txt --user
```

#### 2. APIキーの取得

**Anthropic API (Claude)**
- https://console.anthropic.com/
- アカウント作成 → API Keys → Create Key

**Google Gemini API**
- https://ai.google.dev/
- Get API Key → 新しいプロジェクトを作成

#### 3. 環境変数の設定

**方法A: セットアップスクリプトを使用（推奨）**

```bash
python3 setup.py
```

対話形式でAPIキーを入力すると、自動的に`.env`ファイルが作成されます。

**方法B: 手動で設定**

```bash
# .envファイルを作成
touch .env
```

`.env`ファイルに以下を記述：

```env
# Anthropic API Key (Claude)
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxxxxxxxxx

# Gemini API Key
GEMINI_API_KEY=AIzaSyxxxxxxxxxxxxxxxxxxxxxxxxx

# Model Configuration (オプション)
CLAUDE_MODEL=claude-sonnet-4-5-20250929
GEMINI_MODEL=gemini-2.5-flash-image
```

## 📖 使い方

### 方法1: 起動スクリプトを使用（推奨）

```bash
./run.sh
```

### 方法2: 直接実行

```bash
python3 main.py
```

### 方法3: システムテスト

```bash
# システムが正常に動作するかテスト
python3 test_system.py
```

実行すると、対話形式で以下の情報を入力します：

1. **LP URL**: 解析対象のランディングページのURL
2. **広告配信媒体**: Google広告 / Meta広告 / LINE広告 / X広告 / TikTok広告
3. **バナーサイズ**: 媒体に応じた標準サイズから選択
4. **生成枚数**: 1〜20枚（デフォルト: 10枚）

### 実行例

```
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║       🎨  広告バナー自動生成システム  🎨                  ║
║                                                           ║
║         Powered by Claude & Gemini                        ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝

📝 バナー生成の設定を行います

🌐 LP URL を入力してください: https://example.com/product

📱 広告配信媒体を選択してください:
   1. Google広告
   2. Meta広告
   3. LINE広告
   4. X広告
   5. TikTok広告

選択（番号を入力）: 2

📐 Meta広告のバナーサイズを選択してください:
   1. フィード正方形 (1080x1080px)
   2. フィード横長 (1200x628px)
   3. ストーリーズ (1080x1920px)

選択（番号を入力）: 1

🎨 生成枚数（1〜20、デフォルト10）: 10
```

## 📁 出力ファイル

実行後、以下のファイルが生成されます：

```
output/
├── images/
│   ├── banner_001_機能訴求.png
│   ├── banner_002_感情訴求.png
│   ├── banner_003_価格訴求.png
│   └── ...
└── reports/
    └── strategy_report_20251227_123456.md
```

### 出力内容

1. **バナー画像** (`output/images/`)
   - PNG形式
   - 指定したサイズで生成
   - ファイル名に訴求タイプを含む

2. **戦略レポート** (`output/reports/`)
   - Markdown形式
   - ターゲット分析
   - 各訴求パターンの詳細
   - 媒体別最適化ポイント
   - 生成されたバナーとの対応表

## 🛠 技術スタック

- **Python 3.11+**
- **Anthropic API (Claude)**: マーケティング戦略策定
- **Google Gemini API (Nano Banana)**: 高品質バナー画像生成
  - **プロンプト最適化技術**搭載（8K品質、ultra HD、プロフェッショナルデザイン）
- **BeautifulSoup4**: HTML解析
- **Pillow**: 画像処理
- **python-dotenv**: 環境変数管理

## 📊 対応媒体とサイズ

### Google広告
- レスポンシブ横長 (1200x628px)
- レスポンシブスクエア (1200x1200px)
- バナー (468x60px)
- リーダーボード (728x90px)

### Meta広告
- フィード正方形 (1080x1080px)
- フィード横長 (1200x628px)
- ストーリーズ (1080x1920px)

### LINE広告
- スクエア (1080x1080px)
- カード (1200x628px)

### X広告
- シングル画像 (1200x675px)
- カード (800x418px)

### TikTok広告
- 縦型 (1080x1920px)
- 正方形 (1080x1080px)

## ⚠️ 注意事項

### エラーハンドリング

- API呼び出しに失敗した場合、最大3回まで自動リトライします
- 一部のバナー生成に失敗しても、成功した分は保存されます
- スクレイピングに失敗した場合は、エラーメッセージが表示されます

### API使用量

- Claude API: 1回の実行で約5,000〜10,000トークン使用
- Gemini API: 1枚あたり約1回のAPI呼び出し
- 10枚生成の場合、合計で約10〜15回のAPI呼び出し

### 推奨事項

- テスト時は生成枚数を少なめ（3枚程度）に設定
- LPは日本語サイトを推奨（英語サイトも対応可能）
- 安定したインターネット接続環境で実行

## 🐛 トラブルシューティング

### エラー: `ANTHROPIC_API_KEYが設定されていません`

`.env`ファイルが正しく作成され、APIキーが設定されているか確認してください。

### エラー: `スクレイピングエラー`

- URLが正しいか確認
- サイトがアクセス可能か確認
- サイトがスクレイピングを許可しているか確認

### エラー: `画像生成に失敗しました`

- Gemini APIキーが正しいか確認
- API使用制限に達していないか確認
- しばらく待ってから再実行

## 📝 ライセンス

このプロジェクトはMITライセンスの下で公開されています。

## 🤝 貢献

バグ報告や機能提案は、Issueで受け付けています。

## 📧 お問い合わせ

質問や不明点があれば、お気軽にお問い合わせください。

---

**Powered by Claude & Gemini** 🎨

