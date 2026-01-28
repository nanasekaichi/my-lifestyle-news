import streamlit as st
import feedparser
from urllib.parse import quote

# ページ設定
st.set_page_config(page_title="My Minimalist & Gaming Life", page_icon="✨", layout="wide")

# カスタムCSS（さわらびゴシック、薄いくすみピンク、ボックスデザイン）
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Sawarabi+Gothic&display=swap');

    html, body, [class*="css"] {
        font-family: 'Sawarabi Gothic', sans-serif;
        background-color: #fdfafb; /* 背景：ごく薄いくすみピンク */
        color: #4a4a4a;
    }

    .category-box {
        background-color: #f5eaea; /* ボックス：くすみピンク */
        padding: 18px;
        border-radius: 12px;
        margin-bottom: 20px;
        border: 1px solid #ebdbdb;
    }

    .box-title {
        font-size: 18px;
        font-weight: bold;
        color: #8e6d6d;
        margin-bottom: 12px;
        border-bottom: 1px solid #ffffff;
        padding-bottom: 5px;
    }

    .news-item {
        background-color: rgba(255, 255, 255, 0.4);
        padding: 8px 12px;
        border-radius: 6px;
        margin-bottom: 6px;
    }

    .news-link {
        text-decoration: none !important;
        color: #5d4a4a !important;
        font-size: 15px;
    }

    .news-link:hover {
        color: #a67c7c !important;
        text-decoration: underline !important;
    }

    .news-meta {
        font-size: 10px;
        color: #9e8a8a;
    }
    </style>
    """, unsafe_allow_html=True)

# はてなブログのRSSを取得する関数
def get_hatena_rss(keyword):
    # 日本語キーワードをURL用にエンコード
    encoded_kw = quote(keyword)
    return f"https://b.hatena.ne.jp/keyword/{encoded_kw}?mode=rss&sort=recent"

# 表示したいカテゴリとキーワード
CATEGORIES = {
    "ミニマリスト": "ミニマリスト",
    "断捨離": "断捨離",
    "捨て活": "捨て活",
    "積みゲー": "積みゲー消化",
    "ゲーム攻略情報": "RPG クリア時間"
}

st.title("Lifestyle & Gaming Reader")

# 各カテゴリをループで回してボックスを作成
for label, kw in CATEGORIES.items():
    st.markdown(f'<div class="category-box"><div class="box-title">{label}</div>', unsafe_allow_html=True)
    
    feed = feedparser.parse(get_hatena_rss(kw))
    
    if feed.entries:
        # 重複を避けつつ最新5件を表示
        seen_titles = set()
        count = 0
        for entry in feed.entries:
            if entry.title not in seen_titles and count < 5:
                st.markdown(f"""
                    <div class="news-item">
                        <a class="news-link" href="{entry.link}" target="_blank">{entry.title}</a>
                        <div class="news-meta">{entry.get('author', 'Hatena Blog')} | {entry.get('updated', '')}</div>
                    </div>
                    """, unsafe_allow_html=True)
                seen_titles.add(entry.title)
                count += 1
    else:
        st.write("最新記事が見つかりませんでした。")
        
    st.markdown('</div>', unsafe_allow_html=True)

# サイドバー
if st.sidebar.button('再読み込み'):
    st.rerun()
