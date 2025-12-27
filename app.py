"""
広告バナー自動生成システム - Webアプリケーション

Streamlitベースのモダンなウェブインターフェース
"""

import streamlit as st
import os
import sys
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv

# プロジェクトルートをパスに追加
sys.path.insert(0, str(Path(__file__).parent))

from src.config import BANNER_SIZES, PLATFORM_NAMES
from src.scraper import scrape_lp
from src.strategy import generate_marketing_strategy
from src.banner_generator import generate_all_banners
from src.utils import save_strategy_report

# 環境変数を読み込み
load_dotenv()

# ページ設定
st.set_page_config(
    page_title="広告バナー自動生成システム",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# カスタムCSS
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .step-header {
        background: #f0f2f6;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
        border-left: 4px solid #667eea;
    }
    .success-box {
        background: #d4edda;
        border: 1px solid #c3e6cb;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .info-box {
        background: #d1ecf1;
        border: 1px solid #bee5eb;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .warning-box {
        background: #fff3cd;
        border: 1px solid #ffeaa7;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: bold;
        padding: 0.75rem;
        border-radius: 5px;
        border: none;
        font-size: 1.1rem;
    }
    .stButton>button:hover {
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
    }
</style>
""", unsafe_allow_html=True)


def check_api_keys():
    """
    APIキーが設定されているかチェック
    
    本番環境では、サーバー管理者が.envファイルまたは環境変数でAPIキーを設定します。
    ユーザーはAPIキーを意識する必要はありません。
    """
    anthropic_key = os.getenv('ANTHROPIC_API_KEY')
    gemini_key = os.getenv('GEMINI_API_KEY')
    
    return (
        anthropic_key and anthropic_key != 'your_anthropic_api_key_here',
        gemini_key and gemini_key != 'your_gemini_api_key_here'
    )


def main():
    """メインアプリケーション"""
    
    # ヘッダー
    st.markdown("""
    <div class="main-header">
        <h1>🎨 広告バナー自動生成システム</h1>
        <p>AI-Powered Banner Generation Tool</p>
        <p style="font-size: 0.9rem; opacity: 0.9;">Claude × Gemini</p>
    </div>
    """, unsafe_allow_html=True)
    
    # APIキーチェック（本番環境向け）
    has_anthropic, has_gemini = check_api_keys()
    
    if not has_anthropic or not has_gemini:
        st.error("🔧 サービスが準備中です")
        st.markdown("""
        <div class="warning-box">
            <h4>システム管理者へのお知らせ</h4>
            <p>このサービスを利用可能にするには、以下の環境変数を設定してください：</p>
            <ul>
                <li><code>ANTHROPIC_API_KEY</code>: Claude API キー</li>
                <li><code>GEMINI_API_KEY</code>: Gemini API キー</li>
            </ul>
            <p style="margin-top: 1rem;">
            <strong>Render/Heroku/Vercelなどでデプロイする場合:</strong><br>
            ダッシュボードの環境変数設定で上記2つのキーを追加してください。
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # 詳細情報をエキスパンダーで表示
        with st.expander("🔧 管理者向け: セットアップ方法"):
            st.markdown("""
            ### ローカル開発環境
            ```bash
            # .envファイルを作成
            ANTHROPIC_API_KEY=your_key_here
            GEMINI_API_KEY=your_key_here
            ```
            
            ### Renderでのデプロイ
            1. ダッシュボード → Environment
            2. Add Environment Variable
            3. ANTHROPIC_API_KEY と GEMINI_API_KEY を追加
            
            ### Herokuでのデプロイ
            ```bash
            heroku config:set ANTHROPIC_API_KEY=your_key
            heroku config:set GEMINI_API_KEY=your_key
            ```
            
            ### Vercelでのデプロイ
            1. Settings → Environment Variables
            2. ANTHROPIC_API_KEY と GEMINI_API_KEY を追加
            """)
        return
    
    # サイドバー - システム情報
    with st.sidebar:
        st.header("📊 システム情報")
        st.success("✅ システム稼働中")
        
        st.markdown("---")
        st.subheader("🎯 主要機能")
        st.markdown("""
        - ✨ **LP自動解析**
          URLから自動で情報抽出
        
        - 🧠 **AI戦略策定**
          Claude Sonnet 4.5
        
        - 🎨 **高品質バナー生成**
          Gemini Nano Banana
        
        - 📊 **レポート出力**
          戦略＋バナー一式
        """)
        
        st.markdown("---")
        st.subheader("💡 最新機能")
        st.info("""
        **プロンプト最適化搭載**
        - 8K品質、ultra HD
        - 解像度 +150%向上
        - プロレベルデザイン
        - 濁りのないクリアな画像
        """)
        
        st.markdown("---")
        st.subheader("📈 対応媒体")
        st.markdown("""
        - Google広告
        - Meta広告
        - LINE広告
        - X広告
        - TikTok広告
        """)
        
        st.markdown("---")
        st.caption("v1.2.0 (本番対応版)")
        st.caption("Powered by Claude & Gemini")
    
    # メインコンテンツ
    st.markdown('<div class="step-header"><h3>📝 ステップ1: 基本情報を入力</h3></div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        lp_url = st.text_input(
            "🌐 LP URL",
            placeholder="https://example.com/product-lp",
            help="解析対象のランディングページのURLを入力"
        )
    
    with col2:
        platform = st.selectbox(
            "📱 広告配信媒体",
            options=list(PLATFORM_NAMES.keys()),
            format_func=lambda x: PLATFORM_NAMES[x],
            help="バナーを配信する広告媒体を選択"
        )
    
    # バナーサイズ選択
    if platform:
        sizes = BANNER_SIZES[platform]
        size_options = {f"{s['name']} ({s['width']}x{s['height']}px)": s for s in sizes}
        
        selected_size_name = st.selectbox(
            "📐 バナーサイズ",
            options=list(size_options.keys()),
            help="生成するバナーのサイズを選択"
        )
        selected_size = size_options[selected_size_name]
    
    # 生成枚数
    num_banners = st.slider(
        "🎨 生成枚数",
        min_value=1,
        max_value=20,
        value=10,
        help="生成するバナーの枚数（多いほど時間がかかります）"
    )
    
    # 推定情報
    st.markdown('<div class="info-box">', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("📊 生成枚数", f"{num_banners}枚")
    with col2:
        estimated_time = num_banners * 0.5  # 1枚約30秒
        st.metric("⏱️ 推定時間", f"約{estimated_time:.0f}分")
    with col3:
        estimated_cost = num_banners * 0.05
        st.metric("💰 推定コスト", f"約${estimated_cost:.2f}")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # 生成ボタン
    st.markdown('<div class="step-header"><h3>🚀 ステップ2: バナーを生成</h3></div>', unsafe_allow_html=True)
    
    generate_button = st.button("🎨 バナーを生成する", type="primary", use_container_width=True)
    
    # 生成処理
    if generate_button:
        if not lp_url:
            st.error("❌ LP URLを入力してください")
            return
        
        # プログレスバー
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        try:
            # ステップ1: LP解析
            status_text.info("🔍 ステップ1/4: LP解析中...")
            progress_bar.progress(10)
            
            with st.spinner("LPを解析しています..."):
                lp_content = scrape_lp(lp_url)
            
            st.success(f"✅ LP解析完了: {lp_content.get('title', 'N/A')[:50]}...")
            progress_bar.progress(25)
            
            # ステップ2: 戦略策定
            status_text.info("🧠 ステップ2/4: マーケティング戦略策定中...")
            
            with st.spinner(f"Claude APIで{num_banners}パターンの訴求戦略を生成しています..."):
                strategy = generate_marketing_strategy(
                    lp_content=lp_content,
                    platform=platform,
                    banner_size=selected_size,
                    num_variations=num_banners
                )
            
            st.success(f"✅ 戦略策定完了: {len(strategy.get('appeals', []))}パターン生成")
            progress_bar.progress(50)
            
            # 戦略の表示（エキスパンダー）
            with st.expander("📋 生成された戦略を確認"):
                st.markdown(f"**ターゲット分析:**\n{strategy.get('target_persona', 'N/A')}")
                st.markdown("---")
                st.markdown(f"**価値提案:**\n{strategy.get('value_proposition', 'N/A')}")
                st.markdown("---")
                st.markdown("**訴求パターン:**")
                for i, appeal in enumerate(strategy.get('appeals', [])[:3], 1):
                    st.markdown(f"{i}. **{appeal.get('type')}**: {appeal.get('headline')}")
                if len(strategy.get('appeals', [])) > 3:
                    st.caption(f"...他{len(strategy.get('appeals', [])) - 3}パターン")
            
            # ステップ3: バナー生成
            status_text.info("🎨 ステップ3/4: バナー画像生成中...")
            
            output_dir = Path("output/images")
            
            with st.spinner(f"Gemini APIで{num_banners}枚のバナーを生成しています..."):
                # バナー生成の進捗を表示
                banner_progress = st.empty()
                
                saved_files = []
                appeals = strategy.get('appeals', [])
                
                for i, appeal in enumerate(appeals, 1):
                    banner_progress.info(f"🎨 バナー生成中... ({i}/{len(appeals)}) - {appeal.get('type', '不明')}")
                    
                    try:
                        from src.banner_generator import generate_banner
                        import time
                        
                        image_data = generate_banner(
                            appeal=appeal,
                            width=selected_size['width'],
                            height=selected_size['height'],
                            lp_content=lp_content,
                            appeal_index=i
                        )
                        
                        # ファイル保存
                        output_dir.mkdir(parents=True, exist_ok=True)
                        appeal_type = appeal.get('type', 'unknown').replace('/', '_')
                        filename = f"banner_{i:03d}_{appeal_type}.png"
                        filepath = output_dir / filename
                        
                        with open(filepath, 'wb') as f:
                            f.write(image_data)
                        
                        saved_files.append(str(filepath))
                        
                        # 進捗更新
                        current_progress = 50 + (i / len(appeals)) * 40
                        progress_bar.progress(int(current_progress))
                        
                        time.sleep(1)  # API制限考慮
                        
                    except Exception as e:
                        st.warning(f"⚠️ バナー{i}の生成に失敗: {str(e)}")
                        continue
                
                banner_progress.empty()
            
            st.success(f"✅ バナー生成完了: {len(saved_files)}/{num_banners}枚")
            progress_bar.progress(90)
            
            # ステップ4: レポート出力
            status_text.info("📝 ステップ4/4: レポート出力中...")
            
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            report_path = f"output/reports/strategy_report_{timestamp}.md"
            
            save_strategy_report(
                strategy=strategy,
                lp_url=lp_url,
                platform=platform,
                banner_size=selected_size,
                saved_files=saved_files,
                output_path=report_path
            )
            
            progress_bar.progress(100)
            status_text.success("✅ すべての処理が完了しました！")
            
            # 結果表示
            st.markdown('<div class="step-header"><h3>🎉 生成結果</h3></div>', unsafe_allow_html=True)
            
            st.markdown(f"""
            <div class="success-box">
                <h4>✅ バナー生成が完了しました！</h4>
                <p><strong>生成枚数:</strong> {len(saved_files)}/{num_banners}枚</p>
                <p><strong>出力先:</strong> output/images/</p>
                <p><strong>レポート:</strong> {report_path}</p>
            </div>
            """, unsafe_allow_html=True)
            
            # 生成されたバナーを表示
            st.subheader("📸 生成されたバナー")
            
            cols = st.columns(3)
            for i, filepath in enumerate(saved_files):
                with cols[i % 3]:
                    try:
                        st.image(filepath, caption=Path(filepath).name, use_container_width=True)
                    except:
                        st.error(f"画像の表示に失敗: {Path(filepath).name}")
            
            # ダウンロードボタン
            st.markdown("---")
            st.subheader("💾 ダウンロード")
            
            for filepath in saved_files:
                with open(filepath, 'rb') as f:
                    st.download_button(
                        label=f"📥 {Path(filepath).name}",
                        data=f,
                        file_name=Path(filepath).name,
                        mime="image/png"
                    )
            
        except Exception as e:
            st.error(f"❌ エラーが発生しました: {str(e)}")
            st.exception(e)


if __name__ == "__main__":
    main()

