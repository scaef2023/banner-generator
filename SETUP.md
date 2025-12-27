# セットアップガイド

## 📋 事前準備

広告バナー自動生成システムを使用する前に、以下の準備を行ってください。

## 1. APIキーの取得

### Anthropic API Key（Claude）

1. https://console.anthropic.com/ にアクセス
2. アカウントを作成またはログイン
3. API Keysセクションで新しいキーを作成
4. キーをコピーして保存

### Google Gemini API Key

1. https://ai.google.dev/ にアクセス
2. Googleアカウントでログイン
3. "Get API Key"をクリック
4. 新しいプロジェクトを作成するか、既存のプロジェクトを選択
5. API Keyをコピーして保存

## 2. 環境変数の設定

プロジェクトのルートディレクトリに `.env` ファイルを作成します：

```bash
# Macの場合
touch .env

# Windowsの場合
type nul > .env
```

`.env` ファイルに以下の内容を記述します：

```env
# Anthropic API Key (Claude)
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# Gemini API Key
GEMINI_API_KEY=AIzaSyxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# Model Configuration（オプション、デフォルト値が設定されています）
CLAUDE_MODEL=claude-sonnet-4-5-20250929
GEMINI_MODEL=gemini-2.5-flash-image
```

**重要**: 
- `your_anthropic_api_key_here` と `your_gemini_api_key_here` を実際のAPIキーに置き換えてください
- `.env` ファイルは絶対に公開しないでください（Gitにコミットしない）

## 3. 依存パッケージのインストール

```bash
# プロジェクトディレクトリに移動
cd "バナー生成ツール"

# 依存パッケージをインストール
pip install -r requirements.txt
```

### エラーが発生した場合

Python仮想環境を使用することを推奨します：

```bash
# 仮想環境を作成
python -m venv venv

# 仮想環境を有効化（Mac/Linux）
source venv/bin/activate

# 仮想環境を有効化（Windows）
venv\Scripts\activate

# 依存パッケージをインストール
pip install -r requirements.txt
```

## 4. 動作確認

セットアップが完了したら、以下のコマンドで動作確認を行います：

```bash
python main.py
```

テスト実行時は、生成枚数を少なめ（3枚程度）に設定することを推奨します。

## 5. トラブルシューティング

### `ModuleNotFoundError: No module named 'xxx'`

依存パッケージがインストールされていません：

```bash
pip install -r requirements.txt
```

### `ANTHROPIC_API_KEYが設定されていません`

`.env` ファイルが正しく作成されているか確認してください：

```bash
# ファイルが存在するか確認
ls -la .env

# 内容を確認
cat .env
```

### `スクレイピングエラー`

- URLが正しいか確認
- インターネット接続を確認
- サイトがアクセス可能か確認

### `画像生成に失敗しました`

- Gemini API Keyが正しいか確認
- API使用制限に達していないか確認
- しばらく待ってから再実行

## 6. 推奨設定

### 初回実行時

- 生成枚数: 3枚
- LP URL: 自社サイトまたは公開されているサンプルLP
- 所要時間: 約2〜3分

### 本番実行時

- 生成枚数: 10枚
- 所要時間: 約5〜10分

## 7. よくある質問

**Q: APIキーの料金はいくらですか？**

A: 
- Anthropic API: 従量課金制。1回の実行で約$0.10〜0.20程度
- Gemini API: 無料枠あり。詳細は各サービスの料金ページを参照

**Q: どのようなLPに対応していますか？**

A: 日本語・英語のランディングページに対応しています。HTMLで構築されたサイトであれば基本的に解析可能です。

**Q: 生成されたバナーは商用利用できますか？**

A: 各APIの利用規約に従ってください。一般的には商用利用可能ですが、詳細は各サービスの規約を確認してください。

**Q: バナーのデザインをカスタマイズできますか？**

A: 現在のバージョンではAIが自動でデザインを生成します。将来のバージョンでカスタマイズ機能を追加予定です。

## 8. サポート

問題が解決しない場合は、以下の情報を添えてお問い合わせください：

- エラーメッセージ全文
- 実行環境（OS、Pythonバージョン）
- 実行したコマンド
- `.env`ファイルの内容（APIキーは含めないでください）

---

セットアップが完了したら、`README.md` を参照して使用方法を確認してください。

