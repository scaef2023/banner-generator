# 広告バナー自動生成システム - 要件定義書

## 1. プロジェクト概要

### 1.1 目的
広告用LPのURLを入力すると、マーケティング戦略の策定・訴求設計を自動で行い、広告バナーを10枚自動生成するシステムを開発する。

### 1.2 システム概要図
```
[入力]
  ├── LP URL
  ├── 広告配信媒体
  └── バナーサイズ
       ↓
[処理1] LP解析（スクレイピング）
       ↓
[処理2] Claude API（マーケティング戦略・訴求設計）
       ↓
[処理3] Gemini Nano Banana API（バナー画像生成 × 10枚）
       ↓
[出力] バナー画像ファイル（10枚）+ 戦略レポート
```

---

## 2. 機能要件

### 2.1 入力機能
| 項目 | 必須 | 形式 | 説明 |
|------|------|------|------|
| LP URL | ○ | URL文字列 | 解析対象のランディングページURL |
| 広告配信媒体 | ○ | 選択式 | Google広告 / Meta広告 / LINE広告 / X広告 / TikTok広告 / その他 |
| バナーサイズ | ○ | 選択式または数値入力 | 媒体に応じた標準サイズから選択、またはカスタムサイズ入力 |
| 生成枚数 | △ | 数値 | デフォルト10枚、1〜20枚で指定可能 |

### 2.2 LP解析機能
- 指定URLからHTMLを取得
- 以下の情報を抽出：
  - ページタイトル
  - メタディスクリプション
  - 見出し（h1〜h3）
  - 本文テキスト（主要なコンテンツ）
  - 画像URL（メイン画像、商品画像など）
  - CTA（Call to Action）テキスト
  - 価格情報（あれば）
  - 特典・キャンペーン情報（あれば）

### 2.3 マーケティング戦略策定機能（Claude API）
Claude Sonnet 4.5 または Opus 4.5 を使用し、以下を生成：

1. **ターゲット分析**
   - 想定ペルソナ（年齢、性別、課題、ニーズ）
   - 購買心理の仮説

2. **訴求軸の設計**（10パターン）
   - 各訴求の切り口（機能訴求/感情訴求/価格訴求/限定訴求など）
   - キャッチコピー案
   - サブコピー案
   - 推奨ビジュアルイメージの説明

3. **媒体別の最適化ポイント**
   - 選択された媒体の特性に合わせたアドバイス

### 2.4 バナー生成機能（Gemini Nano Banana API）
- Claude が生成した訴求設計をもとにプロンプトを構築
- 指定サイズでバナー画像を生成
- 10枚の異なるバリエーションを生成

### 2.5 出力機能
- 生成されたバナー画像をローカルに保存
- 戦略レポート（Markdown形式）を出力
- 生成ログの記録

---

## 3. 非機能要件

### 3.1 パフォーマンス
- 1回の実行で全処理完了まで：5分以内目標
- バナー1枚あたりの生成時間：30秒以内

### 3.2 エラーハンドリング
- API呼び出し失敗時のリトライ（最大3回）
- スクレイピング失敗時の適切なエラーメッセージ
- 部分的な成功でも生成済みファイルは保存

### 3.3 セキュリティ
- APIキーは環境変数で管理（.envファイル）
- .envファイルは.gitignoreに追加

---

## 4. 技術スタック

### 4.1 言語・フレームワーク
- **言語**: Python 3.11+
- **パッケージ管理**: pip（requirements.txt）

### 4.2 主要ライブラリ
```
anthropic          # Claude API クライアント
google-genai       # Gemini API クライアント
requests           # HTTP通信
beautifulsoup4     # HTMLパース
Pillow             # 画像処理
python-dotenv      # 環境変数管理
```

### 4.3 外部API
| API | 用途 | モデル |
|-----|------|--------|
| Anthropic API | マーケティング戦略策定 | claude-sonnet-4-5-20250929（推奨）または claude-opus-4-5-20251101 |
| Gemini API | バナー画像生成 | gemini-2.5-flash-image（Nano Banana）または gemini-3-pro-image-preview（Nano Banana Pro） |

---

## 5. バナーサイズ仕様

### 5.1 媒体別標準サイズ
```python
BANNER_SIZES = {
    "google": [
        {"name": "レスポンシブ横長", "width": 1200, "height": 628},
        {"name": "レスポンシブスクエア", "width": 1200, "height": 1200},
        {"name": "バナー", "width": 468, "height": 60},
        {"name": "リーダーボード", "width": 728, "height": 90},
    ],
    "meta": [
        {"name": "フィード正方形", "width": 1080, "height": 1080},
        {"name": "フィード横長", "width": 1200, "height": 628},
        {"name": "ストーリーズ", "width": 1080, "height": 1920},
    ],
    "line": [
        {"name": "スクエア", "width": 1080, "height": 1080},
        {"name": "カード", "width": 1200, "height": 628},
    ],
    "x": [
        {"name": "シングル画像", "width": 1200, "height": 675},
        {"name": "カード", "width": 800, "height": 418},
    ],
    "tiktok": [
        {"name": "縦型", "width": 1080, "height": 1920},
        {"name": "正方形", "width": 1080, "height": 1080},
    ],
}
```

---

## 6. ディレクトリ構成

```
banner-generator/
├── main.py                 # エントリーポイント
├── requirements.txt        # 依存パッケージ
├── .env.example           # 環境変数サンプル
├── .gitignore
├── README.md
│
├── src/
│   ├── __init__.py
│   ├── scraper.py         # LP解析モジュール
│   ├── strategy.py        # Claude API連携（戦略策定）
│   ├── banner_generator.py # Gemini API連携（画像生成）
│   ├── config.py          # 設定・定数
│   └── utils.py           # ユーティリティ関数
│
└── output/                 # 生成物の出力先
    ├── images/            # バナー画像
    └── reports/           # 戦略レポート
```

---

## 7. 環境変数

```env
# .env.example
ANTHROPIC_API_KEY=your_anthropic_api_key_here
GEMINI_API_KEY=your_gemini_api_key_here
CLAUDE_MODEL=claude-sonnet-4-5-20250929
GEMINI_MODEL=gemini-2.5-flash-image
```

---

## 8. 入出力例

### 8.1 入力例
```
LP URL: https://example.com/product-lp
広告配信媒体: Meta広告
バナーサイズ: フィード正方形（1080x1080）
生成枚数: 10
```

### 8.2 出力例
```
output/
├── images/
│   ├── banner_001_機能訴求.png
│   ├── banner_002_感情訴求.png
│   ├── banner_003_価格訴求.png
│   ├── ...
│   └── banner_010_限定訴求.png
│
└── reports/
    └── strategy_report_20250627_143022.md
```

---

## 9. 実行方法

```bash
# 1. 依存パッケージのインストール
pip install -r requirements.txt

# 2. 環境変数の設定
cp .env.example .env
# .envファイルを編集してAPIキーを設定

# 3. 実行
python main.py
```

---

## 10. 将来的な拡張案（スコープ外）
- Web UI の追加（Streamlit / Gradio）
- バッチ処理（複数LP一括処理）
- A/Bテスト用のバリエーション自動生成
- 過去の生成履歴管理
- バナーの自動評価・スコアリング

