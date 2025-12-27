# 🚀 本番デプロイ版 README

## 概要

このツールは**本番デプロイ対応**の広告バナー自動生成システムです。

---

## ✅ 本番環境の特徴

### ユーザー体験
- ✅ **ターミナル不要**: ブラウザだけで完結
- ✅ **APIキー不要**: 管理者側で設定済み
- ✅ **URLアクセスのみ**: すぐに利用開始

### 管理者向け
- 🔧 環境変数でAPIキー管理
- 📊 Render/Heroku/Railwayでデプロイ可能
- 🔐 セキュアな構成

---

## 🎯 デプロイ手順（簡易版）

### 1. Renderでデプロイ（推奨・5分）

1. **GitHubにプッシュ**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **Renderに接続**
   - https://render.com/
   - "New Web Service"
   - GitHubリポジトリを選択

3. **設定**
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`

4. **環境変数追加**
   ```
   ANTHROPIC_API_KEY = your_key
   GEMINI_API_KEY = your_key
   ```

5. **デプロイ**
   - 自動的に開始
   - 完了後、URLが発行される

✅ **完了！**

---

## 📝 詳細手順

完全なデプロイガイドは **`DEPLOYMENT.md`** を参照してください。

---

## 🌐 ローカルでの起動

開発・テスト用にローカルで起動する場合：

```bash
# 環境変数を設定（.envファイル）
ANTHROPIC_API_KEY=your_key
GEMINI_API_KEY=your_key

# 起動
streamlit run app.py
```

アクセス: http://localhost:8501

---

## 🎨 主要機能

1. **LP自動解析**
   - URLから自動抽出

2. **AI戦略策定**
   - Claude Sonnet 4.5
   - 10パターンの訴求軸

3. **高品質バナー生成**
   - Gemini Nano Banana
   - プロンプト最適化
   - 8K品質、ultra HD

4. **レポート出力**
   - Markdown形式
   - バナー一覧

---

## 💰 コスト

### ホスティング
- Render Free: 無料（制限あり）
- Render Starter: $7/月

### API
- 1回の生成: $0.20〜0.50
- 100回/月: $20〜50

---

## 📊 対応媒体

- Google広告
- Meta広告
- LINE広告
- X広告
- TikTok広告

---

## 🔐 セキュリティ

- ✅ APIキーは環境変数で管理
- ✅ HTTPS自動対応
- ✅ コードにキーを含まない

---

## 📚 ドキュメント

| ファイル | 内容 |
|---------|------|
| `DEPLOYMENT.md` | 詳細なデプロイ手順 |
| `PROMPT_OPTIMIZATION_GUIDE.md` | プロンプト最適化の解説 |
| `WEB_UI_GUIDE.md` | Web UIの使い方 |
| `README.md` | 基本情報 |

---

## 🎉 すぐに始める

1. `DEPLOYMENT.md` を読む
2. Renderでデプロイ
3. URLを共有
4. ユーザーはすぐに利用開始！

---

**バージョン**: 1.2.0 (本番対応版)  
**最終更新**: 2025年12月27日

