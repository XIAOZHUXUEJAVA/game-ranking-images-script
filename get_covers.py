import requests
from bs4 import BeautifulSoup
import os
import time
import re

BASE_URL = "https://backloggd.com"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/114.0.0.0 Safari/537.36"
}

OUTPUT_FILE = "games_data.js"  # 输出的 JS 文件

def sanitize_filename(name: str) -> str:
    """去除文件名中的非法字符"""
    return re.sub(r'[\\/*?:"<>|]', "", name)

def download_cover(img_url: str, game_title: str, save_dir="./covers"):
    os.makedirs(save_dir, exist_ok=True)
    ext = os.path.splitext(img_url)[1] or ".jpg"
    filename = sanitize_filename(game_title) + ext
    filepath = os.path.join(save_dir, filename)

    try:
        res = requests.get(img_url, headers=HEADERS)
        res.raise_for_status()
        with open(filepath, "wb") as f:
            f.write(res.content)
        print(f"✅ {game_title} → {filepath}")
    except Exception as e:
        print(f"❌ 下载失败 {game_title}: {e}")

def save_game_data_js(game_title: str, output_file=OUTPUT_FILE):
    """保存游戏数据到 JS 文件（对象数组）"""
    game_data = f'''  {{
    id: "{game_title}", 
    title: "{game_title}",
    platform: "Multi",
    year: 2020,
  }},\n'''

    # 如果文件不存在，先写入数组开头
    if not os.path.exists(output_file):
        with open(output_file, "w", encoding="utf-8") as f:
            f.write("const gamesData = [\n")
            f.write(game_data)
    else:
        with open(output_file, "a", encoding="utf-8") as f:
            f.write(game_data)

def close_js_file(output_file=OUTPUT_FILE):
    """在文件最后补上数组结尾"""
    with open(output_file, "a", encoding="utf-8") as f:
        f.write("];\n\nexport default gamesData;\n")

def scrape_popular(max_pages=50):
    # 如果文件已存在，先删除（避免重复追加）
    if os.path.exists(OUTPUT_FILE):
        os.remove(OUTPUT_FILE)

    for page in range(1, max_pages + 1):
        url = f"{BASE_URL}/games/lib/popular?page={page}"
        print(f"\n📄 正在抓取第 {page} 页: {url}")
        res = requests.get(url, headers=HEADERS)
        if res.status_code != 200:
            print(f"❌ 获取失败: {url}")
            break

        soup = BeautifulSoup(res.text, "html.parser")
        cards = soup.select("div.card.mx-auto.game-cover.quick-access")

        if not cards:
            print("⚠️ 没有找到卡片，可能是最后一页。")
            break

        for card in cards:
            img_tag = card.select_one("img.card-img.height")
            title_tag = card.select_one(".game-text-centered")

            if not img_tag or not title_tag:
                continue

            img_url = img_tag["src"]
            game_title = title_tag.text.strip()

            # 下载封面
            download_cover(img_url, game_title)
            # 保存到 JS 文件
            save_game_data_js(game_title)

            # time.sleep(0.5)

    # 补上数组结尾
    close_js_file()

if __name__ == "__main__":
    scrape_popular(max_pages=50)  # 抓取前 2 页
