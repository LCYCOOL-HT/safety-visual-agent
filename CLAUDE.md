# 工安教學圖卡專案（安安工安小學堂）

把使用者提供的工安情境 .md（原文），做成風格統一的 A4 教學圖卡。原文由使用者在對話中附加或指定，專案裡不存放原文。

**做圖卡、封面或改風格時，使用專案 skill `notebook-card`**（`.claude/skills/notebook-card/`）。

## 流程

```
原文 .md  →  notes/<主題>.md  →  html/<主題>.html
```

## 專案結構

| 路徑 | 內容 |
|---|---|
| `project-instructions.md` | Claude 桌面版 Project 的 Instructions 原稿（改 Instructions 時先改這份，再貼過去） |
| `notes/` | 每個情境濃縮成一張卡的內容 |
| `html/` | 圖卡和 `封面.html` |
| `styles/notebook.css` | **手帳筆記風共用樣式**，所有 HTML 都連到這支檔案 |
| `templates/style-guide.md` | 風格規範、一致性檢查表、走樣時的修正方式 |
| `templates/note-template.md` | note 格式 |
| `templates/image-prompts.md` | 吉祥物生圖 prompt（只有新增姿勢時才用） |
| `assets/mascot/` | 吉祥物「安安」：設定圖＋6 個去背姿勢（已定案） |
| `scripts/render.js` | HTML 截圖（Playwright），只用來檢查版面有沒有超出 A4 |
| `scripts/crop_poses.py` | 把姿勢合輯圖裁成單張去背 PNG |

## 已確定的規格

- **一篇情境原文對應一張卡**，目前規劃 29 張，Lesson 編號見 `.claude/skills/notebook-card/lessons.md`。
- **產出只有兩種**：A4 直式圖卡、A4 封面，**成品是 HTML，不產出 PNG**。
- **風格**：手帳筆記風（方格紙、粉彩便利貼、手繪抖動線、紙膠帶、螢光筆、安安貼紙）。
- **不做情境插畫**：圖像只用安安的姿勢貼紙和簡單的線條圖示。
- **檔名**：notes、html 都用情境的中文名稱（＝原文的 title）。

## 內容規則

- 內容只能來自原文，不得自行增加法規要求。
- **語氣輕鬆白話**，不必照抄法條字眼，但觀念一定要正確。
- **數字（%、°C、分貝、公尺、公斤、小時等）必須和原文一致**。這是唯一不能變通的地方。
- 法源只寫在 note 的 frontmatter，以及卡片底部的一行小字。
- 每張卡底部都要有免責聲明。

## 版面預覽（選用）

只用來確認內容有沒有超出 A4，截圖存到暫存資料夾，不放進專案。Playwright 裝在 npx 快取裡，執行前要先設定 NODE_PATH：

```bash
export NODE_PATH="$LOCALAPPDATA/npm-cache/_npx/e41f203b7505f1fb/node_modules"
node scripts/render.js --scale 1 --out <暫存資料夾> html/<主題>.html
```

預覽時要能連網，才會載入 Google Fonts 的霞鶩文楷。

## 待辦

- [x] 動火作業（Lesson 22）、封面
- [ ] 其餘 28 張圖卡
- [ ] 是否 `git init` 做版本控制
