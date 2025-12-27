# 🚀 本番デプロイガイド

このガイドでは、広告バナー自動生成システムを本番環境にデプロイする方法を説明します。

---

## 📋 前提条件

### 必須
- **Anthropic API Key** (Claude)
- **Gemini API Key**
- デプロイ先アカウント（Render / Heroku / Vercel等）

### システム要件
- Python 3.9+
- 2GB以上のメモリ推奨

---

## 🎯 デプロイ方法（3つの選択肢）

### 1️⃣ Render（推奨）- 最も簡単

#### 特徴
- ✅ 無料プランあり
- ✅ 自動デプロイ
- ✅ 環境変数設定が簡単
- ✅ HTTPS自動対応

#### 手順

**Step 1: Renderアカウント作成**
1. https://render.com/ にアクセス
2. GitHubアカウントでサインアップ

**Step 2: リポジトリをGitHubにプッシュ**
```bash
cd "/Users/ishimuramusashi/Desktop/バナー生成ツール"

# Gitリポジトリ初期化
git init
git add .
git commit -m "Initial commit"

# GitHubにプッシュ（事前にGitHubでリポジトリ作成）
git remote add origin https://github.com/YOUR_USERNAME/banner-generator.git
git push -u origin main
```

**Step 3: Renderで新規Webサービス作成**
1. Renderダッシュボード → "New +" → "Web Service"
2. GitHubリポジトリを接続
3. 以下を設定：
   - **Name**: `banner-generator`（任意）
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`
   - **Instance Type**: Free（または有料プラン）

**Step 4: 環境変数を設定**
1. Environment → "Add Environment Variable"
2. 以下を追加：
   ```
   ANTHROPIC_API_KEY = your_anthropic_key_here
   GEMINI_API_KEY = your_gemini_key_here
   ```

**Step 5: デプロイ**
- 自動的にデプロイが開始
- 完了後、URLが発行される（例: `https://banner-generator.onrender.com`）

✅ **完了！このURLでアクセス可能**

---

### 2️⃣ Heroku

#### 特徴
- ✅ 老舗プラットフォーム
- ⚠️ 無料プラン廃止（月$7〜）
- ✅ 豊富なドキュメント

#### 手順

**Step 1: Herokuアカウント作成**
- https://heroku.com/

**Step 2: Heroku CLIインストール**
```bash
brew tap heroku/brew && brew install heroku
```

**Step 3: 追加ファイル作成**

`Procfile` を作成：
```
web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

`runtime.txt` を作成：
```
python-3.9.19
```

**Step 4: デプロイ**
```bash
cd "/Users/ishimuramusashi/Desktop/バナー生成ツール"

# Herokuアプリ作成
heroku create banner-generator

# 環境変数設定
heroku config:set ANTHROPIC_API_KEY=your_key_here
heroku config:set GEMINI_API_KEY=your_key_here

# デプロイ
git init
git add .
git commit -m "Initial commit"
git push heroku main
```

✅ **完了！** `heroku open` でアクセス

---

### 3️⃣ Railway

#### 特徴
- ✅ 無料プランあり（$5クレジット/月）
- ✅ シンプルなUI
- ✅ 高速デプロイ

#### 手順

**Step 1: Railwayアカウント作成**
- https://railway.app/

**Step 2: GitHubリポジトリをデプロイ**
1. "New Project" → "Deploy from GitHub repo"
2. リポジトリを選択

**Step 3: 環境変数設定**
1. Variables → "Add Variable"
2. APIキーを追加

**Step 4: Start Commandを設定**
```
streamlit run app.py --server.port $PORT --server.address 0.0.0.0
```

✅ **完了！** 発行されたURLでアクセス

---

## 🔐 環境変数の設定

どのプラットフォームでも、以下の2つの環境変数が必須です：

```
ANTHROPIC_API_KEY = sk-ant-xxxxxxxxxxxxx
GEMINI_API_KEY = AIzaSyxxxxxxxxxxxxx
```

### APIキーの取得方法

**Anthropic API Key**
1. https://console.anthropic.com/
2. アカウント作成
3. API Keys → Create Key
4. キーをコピー

**Gemini API Key**
1. https://ai.google.dev/
2. Googleアカウントでログイン
3. Get API Key
4. キーをコピー

---

## 📊 本番環境の動作確認

### チェックリスト

1. **URLアクセス** ✅
   - デプロイ先のURLにアクセス
   - ページが正常に表示されるか

2. **APIキー確認** ✅
   - "システム稼働中" と表示されるか
   - エラーメッセージが出ないか

3. **バナー生成テスト** ✅
   - テストURLで3枚生成
   - 正常に完了するか

4. **ダウンロード確認** ✅
   - 生成されたバナーがダウンロードできるか

---

## 💰 コスト見積もり

### ホスティング費用

| プラットフォーム | 無料プラン | 有料プラン |
|----------------|-----------|-----------|
| **Render** | Free（制限あり） | $7/月〜 |
| **Heroku** | なし | $7/月〜 |
| **Railway** | $5クレジット/月 | 従量課金 |

### API費用（使用量による）

| 項目 | 1回あたり | 100回/月 |
|------|----------|---------|
| Claude API | $0.10〜0.20 | $10〜20 |
| Gemini API | $0.10〜0.30 | $10〜30 |
| **合計** | **$0.20〜0.50** | **$20〜50** |

---

## 🛡️ セキュリティ対策

### 推奨設定

1. **HTTPS必須**
   - Render/Heroku/Railwayは自動対応

2. **APIキーの保護**
   - ✅ 環境変数で管理（コードに直接書かない）
   - ✅ .envファイルは.gitignoreに追加済み

3. **レート制限**（オプション）
   ```python
   # app.pyに追加
   if 'request_count' not in st.session_state:
       st.session_state.request_count = 0
   
   if st.session_state.request_count > 10:
       st.error("利用制限に達しました")
       return
   ```

4. **認証機能**（オプション）
   - Streamlit Authenticatorの導入を検討

---

## 📝 デプロイ後のメンテナンス

### ログの確認

**Render**
```
Dashboard → Logs
```

**Heroku**
```bash
heroku logs --tail
```

### アップデート方法

```bash
# コード変更後
git add .
git commit -m "Update features"
git push origin main  # または heroku main
```

自動的に再デプロイされます。

---

## 🐛 トラブルシューティング

### エラー: "APIキーが設定されていません"

**原因**: 環境変数が正しく設定されていない

**解決策**:
1. プラットフォームのダッシュボードで環境変数を確認
2. スペルミスがないか確認
3. アプリを再起動

### エラー: "メモリ不足"

**原因**: 無料プランのメモリ制限

**解決策**:
1. 有料プランにアップグレード
2. 生成枚数を減らす（1回5枚まで等）

### エラー: "ポート接続エラー"

**原因**: Streamlitのポート設定

**解決策**:
Start Commandに `--server.port $PORT` を追加

---

## ✅ デプロイ完了チェックリスト

- [ ] デプロイ先を選択（Render推奨）
- [ ] GitHubリポジトリ作成
- [ ] APIキー取得
- [ ] 環境変数設定
- [ ] デプロイ実行
- [ ] URLアクセス確認
- [ ] バナー生成テスト
- [ ] エラーログ確認

---

## 🎉 本番公開完了！

デプロイが完了すると：

✅ **ユーザーはターミナル不要**
✅ **URLアクセスだけで完結**
✅ **APIキー入力不要**
✅ **すぐにバナー生成可能**

---

**サンプルURL**: 
```
https://your-app-name.onrender.com
```

このURLを共有すれば、誰でも使えます！

---

**作成日**: 2025年12月27日  
**バージョン**: 1.2.0 (本番対応版)

