# 游戏排行榜图片脚本 (Game Ranking Images Script)

这是一个用于从 [backloggd.com](https://backloggd.com) 抓取热门游戏封面图片和游戏数据的自动化脚本工具。

## 📋 项目简介

本项目提供了一套完整的工具链，用于：

- 🎮 抓取 backloggd.com 上的热门游戏列表
- 🖼️ 自动下载游戏封面图片
- 📊 生成结构化的游戏数据文件
- 🔄 更新游戏发行年份信息
- 🧹 去重和数据清理

## 🗂️ 项目结构

```
game-ranking-images-script/
├── covers/                 # 游戏封面图片存储目录
├── get_covers.py           # 主要抓取脚本 - 获取游戏封面和基础数据
├── get_year.py             # 年份更新脚本 - 获取游戏发行年份
├── remove_id.py            # 数据去重脚本 - 移除重复的游戏条目
├── games_data.js           # 生成的游戏数据文件 (JavaScript 格式)
├── games.ts                # TypeScript 游戏数据文件
├── games_dedup.ts          # 去重后的 TypeScript 游戏数据文件
├── .gitignore              # Git 忽略文件配置
└── README.md               # 项目说明文档
```

## 🚀 使用步骤

### 环境准备

1. **安装 Python 依赖**

   ```bash
   pip install requests beautifulsoup4
   ```

2. **创建虚拟环境（推荐）**
   ```bash
   python -m venv myenv
   # Windows
   myenv\Scripts\activate
   # macOS/Linux
   source myenv/bin/activate
   ```

### 基本使用流程

#### 步骤 1: 抓取游戏封面和数据

```bash
python get_covers.py
```

- 📥 从 backloggd.com 抓取前 50 页的热门游戏
- 🖼️ 自动下载游戏封面到 `covers/` 目录
- 📝 生成 `games_data.js` 文件包含基础游戏信息

#### 步骤 2: 更新游戏发行年份（可选）

```bash
python get_year.py
```

- 🔍 访问每个游戏的详情页面
- 📅 获取准确的游戏发行年份
- ✏️ 更新 `games_data.js` 中的年份信息

#### 步骤 3: 数据去重（可选）

```bash
python remove_id.py
```

- 🧹 移除重复的游戏条目
- 📤 生成去重后的 `games_dedup.ts` 文件

## 📁 输出文件说明

### games_data.js

JavaScript 格式的游戏数据文件，包含：

```javascript
const gamesData = [
  {
    id: "游戏名称",
    title: "游戏名称",
    platform: "Multi",
    year: 2020,
  },
  // ...更多游戏数据
];

export default gamesData;
```

### covers/ 目录

- 包含所有下载的游戏封面图片
- 文件名格式：`游戏名称.jpg`
- 自动处理文件名中的非法字符

## ⚙️ 配置选项

### get_covers.py 配置

- `max_pages`: 抓取的页数（默认 50 页）
- `save_dir`: 封面保存目录（默认 `./covers`）
- `OUTPUT_FILE`: 输出文件名（默认 `games_data.js`）

### 请求头配置

脚本使用模拟浏览器的请求头，避免被网站屏蔽：

```python
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/114.0.0.0 Safari/537.36"
}
```

## 🔧 高级功能

### 自定义抓取页数

```python
# 在 get_covers.py 中修改
scrape_popular(max_pages=10)  # 只抓取前 10 页
```

### 文件名处理

脚本自动处理游戏名称中的特殊字符，确保文件名合法：

- 移除 `\/*?:"<>|` 等非法字符
- 保持原始游戏名称的可读性

## 📝 注意事项

1. **网络请求频率**: 脚本包含适当的延时，避免对目标网站造成过大压力
2. **文件覆盖**: 重新运行 `get_covers.py` 会覆盖现有的 `games_data.js` 文件
3. **错误处理**: 脚本包含完善的错误处理，下载失败的游戏会显示错误信息
4. **存储空间**: 大量游戏封面可能占用较多磁盘空间，请确保有足够空间

## 🤝 贡献

欢迎提交 Issue 和 Pull Request 来改进这个项目！

---

**⚠️ 免责声明**: 请合理使用本工具，遵守相关网站的 robots.txt 和使用条款。
