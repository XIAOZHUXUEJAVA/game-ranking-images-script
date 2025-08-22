import requests
from bs4 import BeautifulSoup
import os
import re

BASE_URL = "https://backloggd.com"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/114.0.0.0 Safari/537.36"
}

JS_FILE = "games_data.js"

def slugify(game_id: str) -> str:
    """把游戏 id 转换为 backloggd 的 URL slug"""
    slug = game_id.lower()
    slug = re.sub(r"[^\w\s-]", "", slug)  # 去掉特殊符号（保留字母数字和空格/连字符）
    slug = re.sub(r"\s+", "-", slug)      # 空格变成 -
    return slug.strip("-")

def fetch_release_year(game_id: str) -> int:
    """根据游戏 id 抓取详情页的发行年份"""
    slug = slugify(game_id)
    url = f"{BASE_URL}/games/{slug}/"
    print(f"🔎 正在获取年份: {game_id} → {url}")

    res = requests.get(url, headers=HEADERS)
    if res.status_code != 200:
        print(f"❌ 获取失败: {url}")
        return 2020  # 默认值

    soup = BeautifulSoup(res.text, "html.parser")
    span = soup.select_one("span.sub-title a[href*='release_year']")
    if span:
        year_match = re.search(r"\d{4}", span.text)
        if year_match:
            return int(year_match.group(0))

    return 2020

def update_js_file(js_file=JS_FILE):
    """更新 JS 文件中的 year 字段"""
    if not os.path.exists(js_file):
        print("❌ 没有找到 games_data.js")
        return

    with open(js_file, "r", encoding="utf-8") as f:
        content = f.read()

    # 找到所有 id
    ids = re.findall(r'id:\s*"([^"]+)"', content)

    updated_content = content
    for game_id in ids:
        year = fetch_release_year(game_id)
        print(f"📅 {game_id} → {year}")

        # 替换 year 的值
        updated_content = re.sub(
            rf'(id:\s*"{re.escape(game_id)}".*?\n.*?year:\s*)\d+',
            rf'\g<1>{year}',
            updated_content,
            flags=re.DOTALL
        )

    with open(js_file, "w", encoding="utf-8") as f:
        f.write(updated_content)

    print("✅ 已更新 games_data.js")

if __name__ == "__main__":
    update_js_file()
