"""
設定ファイル - バナーサイズなどの定数を管理
"""

# 媒体別標準バナーサイズ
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

# 媒体の表示名
PLATFORM_NAMES = {
    "google": "Google広告",
    "meta": "Meta広告",
    "line": "LINE広告",
    "x": "X広告",
    "tiktok": "TikTok広告",
}

# リトライ設定
MAX_RETRIES = 3
RETRY_DELAY = 2  # 秒

# タイムアウト設定
REQUEST_TIMEOUT = 30  # 秒

