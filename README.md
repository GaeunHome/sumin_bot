# 裴秀珉老婆機器人陪你寫程式

[![Python](https://img.shields.io/badge/Python-3-3776AB)](https://www.python.org/)
[![Discord](https://img.shields.io/badge/Discord-Bot-5865F2)](https://discord.com/)

## 專案描述

Discord 機器人（測試中），需將機器人邀請至伺服器。

在 Discord 頻道輸入 `>help` 即可了解指令。

## 目標功能

- 連結 YouTube 最新影片即時通知
- 串接 OpenAI 的 API 並進行對話
- 24 小時常駐
- 播放音樂

## 技術資訊

| 項目 | 說明 |
|------|------|
| **語言** | Python |
| **平台** | Discord Bot API |

## 專案結構

```
sumin_bot/
├── src/
│   ├── bot.py              # 機器人主程式
│   ├── cmds/               # 指令模組（啟動時自動載入）
│   │   ├── event.py        # 事件處理
│   │   ├── main.py         # 主要指令
│   │   ├── react.py        # 反應指令
│   │   └── task.py         # 排程任務
│   ├── core/
│   │   └── classes.py      # 核心類別、設定檔路徑
│   └── pic/                # 圖片素材（>photo 指令使用）
│       ├── sumin1.jpg
│       ├── sumin2.jpg
│       └── sumin3.jpg
├── setting.example.json    # 設定檔範例
├── requirements.txt
├── .gitignore
└── README.md
```

## 執行方式

1. 安裝套件

   ```bash
   pip install -r requirements.txt
   ```

2. 複製設定檔範例並填入內容（`setting.json` 已列入 `.gitignore`，Token 不會被上傳）

   ```bash
   cp setting.example.json setting.json
   ```

   | 欄位 | 說明 |
   |------|------|
   | `TOKEN` | Discord Bot Token（[Discord Developer Portal](https://discord.com/developers/applications) 取得） |
   | `channel` | 新成員加入通知與定時訊息要發送的頻道 ID |
   | `Pic` | `>photo` 隨機發送的圖片路徑（相對於專案根目錄） |
   | `time` | 每日定時訊息的時間，格式 `HHMM`（可用 `>set_time` 修改） |

   機器人需在 Developer Portal 開啟 **Message Content Intent**。

3. 啟動機器人

   ```bash
   python src/bot.py
   ```

## 教學材料

- [Proladon](https://www.youtube.com/@Proladon)
- [OpenAI](https://chatgpt.com/)
