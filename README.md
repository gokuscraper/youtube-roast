<p align="center">
  <img src="logo.svg" width="60" alt="YouTube照妖镜 logo">
</p>

<h1 align="center">YouTube照妖镜</h1>

<p align="center">
  <em>AI 驱动的 YouTube 频道分析器 — 毒舌、适合截图转发</em>
</p>

<p align="center">
  <a href="./README.en.md">English</a>
</p>

---

## 概述

YouTube照妖镜是一个单人 YouTube 频道人格分析工具。粘贴频道链接 → 抓取资料和最新视频 → AI 生成 18 维人格分析报告，包含吐槽、长处、弱点、爱情观、账号价值评估等卡片。

基于 [X-POSE](https://github.com/gokuscraper/x-pose) 项目改造，适配 YouTube 平台。

## 效果截图

<p float="left">
  <img src="case/cn/@MrBeast_2_profile (1).png" width="30%" alt="资料与人格简介">
  <img src="case/cn/@MrBeast_3_analysis_a (1).png" width="30%" alt="吐槽卡片">
  <img src="case/cn/@MrBeast_4_analysis_b (1).png" width="30%" alt="分析卡片">
</p>

## 功能

- **抓取** — 通过 [tutubo](https://github.com/pytube/tutubo) 抓取频道资料 + 最新 20 条视频（无需登录）
- **分析** — 将精简的频道资料 + 视频摘要发送给 DeepSeek V4 Pro，返回结构化 JSON
- **18 张报告卡片** — 介绍、吐槽、长处、弱点、爱情、金钱、健康等 18 个维度
- **下载为图片** — 一键截图保存为 PNG（分 4 段 + 全部下载，基于 html2canvas）
- **账号价值评估** — 通过加权公式（订阅者 × 4.5 + 平均观看 × 3.0）估算频道价值
- **中英文切换** — 简体中文 / English 实时切换
- **并发限流** — 防止 Streamlit Cloud 单容器过载

## 快速开始

### 在线体验

👉 **[youtube7.streamlit.app](https://youtube7.streamlit.app)**

### 本地运行

```bash
# 1. 克隆仓库
git clone https://github.com/your-username/youtube-roast.git
cd youtube-roast

# 2. 安装 Python 依赖
pip install -r requirements.txt

# 3. 配置 API 密钥
# 创建 .streamlit/secrets.toml，内容：
# OPENCODE_API_KEY = "sk-your-key-here"
# SILICON_API_KEY = "sk-your-key-here"

# 4. 启动
streamlit run streamlit_app.py
```

### API 密钥

YouTube照妖镜支持两个 AI 后端：
- **OpenCode**（免费，有限次数无需密钥）— `OPENCODE_API_KEY`
- **SiliconFlow**（备用通道）— 到 [SiliconFlow 控制台](https://cloud.siliconflow.cn) 获取 API Key

## 项目结构

```
youtube-roast/
├── streamlit_app.py        # 首页 — 输入链接 → 抓取
├── pages/
│   └── 1_Analysis.py       # 分析报告页（资料 + 统计 + AI 卡片）
├── lib/
│   ├── ai.py               # AI 提示词 & API 调用（YouTube 版）
│   ├── tweet_utils.py      # 视频格式化 & 统计
│   └── sidebar.py          # 侧边栏导航
├── scraper/
│   ├── __init__.py         # 导出 fetch_all, YouTubeChannel, YouTubeVideo
│   ├── fetcher.py          # tutubo 封装 — 抓取频道 + 视频
│   ├── models.py           # YouTubeChannel, YouTubeVideo 数据类
│   └── storage.py          # 本地 JSON 缓存
├── locales/
│   ├── zh.json             # 中文界面文案
│   └── en.json             # 英文界面文案
├── i18n.py                 # 国际化辅助
├── requirements.txt
└── packages.txt            # Streamlit Cloud 系统依赖
```

## 工作原理

```mermaid
flowchart LR
    A[粘贴 YouTube 频道链接] --> B[tutubo 抓取]
    B --> C[频道资料 JSON + 视频列表]
    C --> D[DeepSeek V4 Pro]
    D --> E[18 字段 JSON 报告]
    E --> F[卡片网格 UI]
    F --> G[下载 PNG]
```

1. **输入** — 粘贴 YouTube 频道链接（支持 `@handle`、`https://youtube.com/@handle`、`/channel/UC...`）
2. **抓取** — 通过 tutubo 库直接抓取 YouTube 公开页面，无需浏览器、无需登录
3. **分析** — 精简的频道资料 + 视频摘要发送给 DeepSeek V4 Pro，搭配毒舌提示词
4. **报告** — 18 张卡片在自适应网格中渲染，包含资料卡、视频统计、频道估值
5. **下载** — 分段截图或一键打包下载全部

## 技术栈

| 层 | 技术 |
|---|---|
| 前端 | [Streamlit](https://streamlit.io)（单页应用） |
| AI 模型 | [DeepSeek V4 Pro](https://platform.deepseek.ai) 通过 OpenCode / SiliconFlow |
| 爬虫 | [tutubo](https://github.com/pytube/tutubo)（纯 Python，无需浏览器） |
| 部署 | [Streamlit Cloud](https://streamlit.io/cloud) |
| 协议 | Apache 2.0 |

## 许可证

[Apache 2.0](LICENSE)
