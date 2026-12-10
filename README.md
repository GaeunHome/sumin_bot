# 裴秀珉老婆機器人陪你寫程式

[![Python](https://img.shields.io/badge/Python-3-3776AB)](https://www.python.org/)
[![Discord](https://img.shields.io/badge/Discord-Bot-5865F2)](https://discord.com/)

## 專案描述

以 discord.py 開發的 Discord 機器人，邀請至伺服器後即可使用，指令前綴為 `>`。

在 Discord 頻道輸入 `>help` 即可了解指令。

## 功能特色

| 類型 | 指令／觸發方式 | 說明 |
|------|----------------|------|
| 基本指令 | `>ping` | 回報機器人延遲（ms） |
| | `>hi`、`>info` | 打招呼、以嵌入訊息（Embed）顯示裴秀珉的個人資訊 |
| | `>notice <訊息>` | 讓機器人代為發送公告 |
| | `>clean <數量>` | 刪除頻道中最近的訊息 |
| | `>about youtube_channel`、`>about naver` | 分享官方 YouTube 頻道與幕後照連結 |
| 圖片 | `>photo` | 從設定的圖片中隨機發送一張 |
| 事件 | 新成員加入 | 在指定頻道發送歡迎訊息 |
| | 訊息為「裴秀珉」「秀珉」或 @ 機器人 | 自動回覆問候 |
| | 指令錯誤 | 依錯誤類型回覆（缺少參數、沒有這個指令等） |
| 排程 | 每日定時 | 每天到指定時間向頻道發送一次問候，可用 `>set_channel`、`>set_time` 調整 |
| 管理 | `>load`、`>unload`、`>reload <模組>` | 不重啟機器人，動態載入、卸載或更新指令模組 |

## 系統設計

- **模組化指令（Cog）**：每一類功能寫成一個 Cog 放在 `src/cmds/`，啟動時自動掃描資料夾逐一載入；搭配 `>reload` 可在機器人執行中更新程式。
- **共用基底類別**：`core/classes.py` 的 `Cog_Extension` 統一保存 `bot` 物件，並集中定義專案根目錄與設定檔路徑，不受執行時所在目錄影響。
- **設定與程式分離**：Token、頻道 ID、圖片清單與定時時間都放在 `setting.json`，不寫在程式中。
- **背景排程**：以 `asyncio` 建立背景工作，每秒比對目前時間與設定時間，到點即發送訊息。

## 目標功能

- 連結 YouTube 最新影片即時通知
- 串接 OpenAI 的 API 並進行對話
- 24 小時常駐
- 播放音樂

## 技術資訊

| 項目 | 說明 |
|------|------|
| **語言** | Python（asyncio） |
| **套件** | discord.py 2.x（`commands.Bot`、Cog） |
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

   機器人需在 Developer Portal 的 Bot 頁面開啟 **Message Content Intent** 與 **Server Members Intent**（新成員加入的歡迎訊息需要後者）。沒開的話，啟動時會出現 `PrivilegedIntentsRequired` 錯誤。

3. 啟動機器人

   ```bash
   python src/bot.py
   ```

## 教學材料

- [Proladon](https://www.youtube.com/@Proladon)
- [OpenAI](https://chatgpt.com/)
