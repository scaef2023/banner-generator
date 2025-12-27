"""
LP解析モジュール - ランディングページからコンテンツを抽出
"""

import requests
from bs4 import BeautifulSoup
from typing import Optional
from .config import REQUEST_TIMEOUT


def scrape_lp(url: str) -> dict:
    """
    LPのURLからコンテンツを解析する
    
    Args:
        url: 解析対象のランディングページURL
    
    Returns:
        {
            "title": ページタイトル,
            "meta_description": メタディスクリプション,
            "headings": [h1, h2, h3のリスト],
            "main_text": 本文テキスト（主要なコンテンツ）,
            "images": [画像URLのリスト],
            "cta_text": CTAボタンのテキスト,
            "price": 価格情報（あれば）,
            "campaign": キャンペーン・特典情報（あれば）
        }
    
    Raises:
        Exception: スクレイピングに失敗した場合
    """
    try:
        # User-Agentを設定してHTTPリクエスト
        headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        
        # 文字化け対策: エンコーディングを自動判定
        response.encoding = response.apparent_encoding
        
        # BeautifulSoupでHTMLをパース
        soup = BeautifulSoup(response.text, 'lxml')
        
        # 各要素を抽出
        result = {
            "title": _extract_title(soup),
            "meta_description": _extract_meta_description(soup),
            "headings": _extract_headings(soup),
            "main_text": _extract_main_text(soup),
            "images": _extract_images(soup, url),
            "cta_text": _extract_cta_text(soup),
            "price": _extract_price(soup),
            "campaign": _extract_campaign(soup),
        }
        
        return result
        
    except requests.exceptions.Timeout:
        raise Exception(f"タイムアウト: {url} への接続がタイムアウトしました")
    except requests.exceptions.RequestException as e:
        raise Exception(f"HTTPリクエストエラー: {str(e)}")
    except Exception as e:
        raise Exception(f"スクレイピングエラー: {str(e)}")


def _extract_title(soup: BeautifulSoup) -> Optional[str]:
    """ページタイトルを抽出"""
    title_tag = soup.find('title')
    if title_tag:
        return title_tag.get_text(strip=True)
    
    # titleタグがない場合はh1を試す
    h1_tag = soup.find('h1')
    if h1_tag:
        return h1_tag.get_text(strip=True)
    
    return None


def _extract_meta_description(soup: BeautifulSoup) -> Optional[str]:
    """メタディスクリプションを抽出"""
    meta_desc = soup.find('meta', attrs={'name': 'description'})
    if meta_desc and meta_desc.get('content'):
        return meta_desc.get('content').strip()
    
    # og:descriptionも試す
    og_desc = soup.find('meta', attrs={'property': 'og:description'})
    if og_desc and og_desc.get('content'):
        return og_desc.get('content').strip()
    
    return None


def _extract_headings(soup: BeautifulSoup) -> list[str]:
    """見出し（h1〜h3）を抽出"""
    headings = []
    
    for tag_name in ['h1', 'h2', 'h3']:
        for tag in soup.find_all(tag_name):
            text = tag.get_text(strip=True)
            if text and len(text) > 0:
                headings.append(text)
    
    return headings


def _extract_main_text(soup: BeautifulSoup) -> str:
    """本文テキストを抽出"""
    # scriptタグ、styleタグを削除
    for script in soup(['script', 'style', 'header', 'footer', 'nav']):
        script.decompose()
    
    # pタグとdivタグから本文を取得
    text_elements = []
    
    for tag in soup.find_all(['p', 'div', 'section', 'article']):
        text = tag.get_text(strip=True)
        if text and len(text) > 20:  # 短すぎるテキストは除外
            text_elements.append(text)
    
    # 重複を除去して結合
    unique_texts = []
    seen = set()
    for text in text_elements:
        if text not in seen and len(text) > 20:
            unique_texts.append(text)
            seen.add(text)
    
    return "\n".join(unique_texts[:20])  # 上位20個まで


def _extract_images(soup: BeautifulSoup, base_url: str) -> list[str]:
    """画像URLを抽出"""
    images = []
    
    # imgタグから画像URLを取得
    for img in soup.find_all('img'):
        src = img.get('src') or img.get('data-src')
        if src:
            # 相対URLを絶対URLに変換
            if src.startswith('//'):
                src = 'https:' + src
            elif src.startswith('/'):
                from urllib.parse import urljoin
                src = urljoin(base_url, src)
            
            if src.startswith('http'):
                images.append(src)
    
    # og:imageも取得
    og_image = soup.find('meta', attrs={'property': 'og:image'})
    if og_image and og_image.get('content'):
        images.insert(0, og_image.get('content'))
    
    # 重複を除去
    unique_images = []
    seen = set()
    for img in images:
        if img not in seen:
            unique_images.append(img)
            seen.add(img)
    
    return unique_images[:10]  # 上位10個まで


def _extract_cta_text(soup: BeautifulSoup) -> Optional[str]:
    """CTAボタンのテキストを抽出"""
    # buttonタグ、aタグのclassにbtn/button/ctaなどを含むものを探す
    cta_keywords = ['btn', 'button', 'cta', '申込', '購入', '登録', '無料', 'お問い合わせ']
    
    # buttonタグから探す
    for button in soup.find_all('button'):
        text = button.get_text(strip=True)
        if text:
            return text
    
    # aタグから探す（class属性にキーワードを含む）
    for a in soup.find_all('a'):
        class_str = ' '.join(a.get('class', []))
        if any(keyword in class_str.lower() for keyword in cta_keywords):
            text = a.get_text(strip=True)
            if text:
                return text
    
    # テキストからCTAっぽいものを探す
    for a in soup.find_all('a'):
        text = a.get_text(strip=True)
        if any(keyword in text for keyword in cta_keywords):
            return text
    
    return None


def _extract_price(soup: BeautifulSoup) -> Optional[str]:
    """価格情報を抽出"""
    # 価格関連のキーワード
    price_keywords = ['円', '¥', '円', '税込', '税抜', '価格', '料金']
    
    # class/idに'price'を含む要素を探す
    price_elements = soup.find_all(class_=lambda x: x and 'price' in x.lower())
    price_elements += soup.find_all(id=lambda x: x and 'price' in x.lower())
    
    for element in price_elements:
        text = element.get_text(strip=True)
        if any(keyword in text for keyword in price_keywords):
            return text
    
    # テキストから価格パターンを探す
    import re
    all_text = soup.get_text()
    price_pattern = r'[\d,]+円|¥[\d,]+'
    matches = re.findall(price_pattern, all_text)
    if matches:
        return matches[0]
    
    return None


def _extract_campaign(soup: BeautifulSoup) -> Optional[str]:
    """キャンペーン・特典情報を抽出"""
    campaign_keywords = ['キャンペーン', '特典', '限定', 'プレゼント', '無料', '割引', 'OFF', 'セール']
    
    # class/idにキャンペーン関連を含む要素を探す
    for keyword in ['campaign', 'special', 'offer']:
        elements = soup.find_all(class_=lambda x: x and keyword in x.lower())
        elements += soup.find_all(id=lambda x: x and keyword in x.lower())
        
        for element in elements:
            text = element.get_text(strip=True)
            if text and len(text) < 200:  # 長すぎるのは除外
                return text
    
    # 見出しからキャンペーン情報を探す
    for tag in soup.find_all(['h1', 'h2', 'h3', 'h4', 'p']):
        text = tag.get_text(strip=True)
        if any(keyword in text for keyword in campaign_keywords) and len(text) < 200:
            return text
    
    return None

