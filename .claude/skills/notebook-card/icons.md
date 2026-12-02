# 流程圖示

## 畫圖示的規則

- 畫布 `viewBox="0 0 48 48"`，主體大約佔 36×36，置中。
- 描邊：`stroke="#2B2F36"`（墨水色）、`stroke-width="3"`、`stroke-linecap="round"`、`stroke-linejoin="round"`、`fill="none"`。
- **只填一塊粉彩色**，從這 4 色選一個：`#D6E8FF` 藍、`#FFF1A8` 黃、`#DAF2D0` 綠、`#E8DEFB` 紫。
- 流程**最後一步**（`.s.go`）：描邊改成 `#E23D4B`，填色改成 `#FFD9DC`。
- 只用簡單幾何（矩形、圓、曲線），不畫陰影和漸層，也不放文字。唯一的例外是數字本身就是重點的時候（例如 `18%`）。
- 同一張卡上相鄰的兩個圖示，填色不要一樣。

## 現有圖示庫

直接複製使用。如果是最後一步，記得換成紅色。

| 名稱 | 適合的步驟 | SVG |
|---|---|---|
| 油桶＋閃光 | 清乾淨、清除 | `<svg viewBox="0 0 48 48" fill="none" stroke="#2B2F36" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><rect x="12" y="12" width="22" height="30" rx="4" fill="#D6E8FF"/><path d="M12 20h22M12 34h22M40 4v8M36 8h8"/></svg>` |
| 氣體偵測器 | 測一測、測定 | `<svg viewBox="0 0 48 48" fill="none" stroke="#2B2F36" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><rect x="15" y="6" width="18" height="36" rx="5" fill="#FFF1A8"/><rect x="19" y="11" width="10" height="9" rx="1.5" fill="#DAF2D0"/><circle cx="24" cy="32" r="3"/><path d="M8 16q-4 7 0 14M40 16q4 7 0 14"/></svg>` |
| 打勾夾板 | 拿許可、確認、簽核 | `<svg viewBox="0 0 48 48" fill="none" stroke="#2B2F36" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><rect x="10" y="8" width="28" height="36" rx="3" fill="#E8DEFB"/><rect x="18" y="4" width="12" height="8" rx="2" fill="#fff"/><path d="M17 27l5 5 10-11"/></svg>` |
| 火焰（紅） | 點火、動火 | `<svg viewBox="0 0 48 48" fill="#FFD9DC" stroke="#E23D4B" stroke-width="3" stroke-linejoin="round"><path d="M24 4C30 14 38 18 36 30 35 40 28 44 24 44 18 44 12 40 12 31 12 24 17 21 19 14 21 20 24 22 26 20 28 15 24 10 24 4Z"/></svg>` |
| 放大鏡 | 找、查、檢查 | `<svg viewBox="0 0 48 48" fill="none" stroke="#2B2F36" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><circle cx="21" cy="21" r="12" fill="#D6E8FF"/><path d="M30 30l11 11"/></svg>` |
| 便利貼 | 看重點、閱讀、SDS | `<svg viewBox="0 0 48 48" fill="none" stroke="#2B2F36" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="30" height="30" rx="3" fill="#FFF1A8"/><path d="M15 19h18M15 26h18M15 33h10"/></svg>` |
| 數字牌 | 記住某個數字 | `<svg viewBox="0 0 48 48" fill="none" stroke="#2B2F36" stroke-width="3" stroke-linejoin="round"><rect x="6" y="12" width="36" height="24" rx="5" fill="#DAF2D0"/><text x="24" y="30" text-anchor="middle" font-size="15" font-weight="700" fill="#2B2F36" stroke="none" font-family="Noto Sans TC,sans-serif">18%</text></svg>` |
| 安全帽 | 上工、開始作業、戴防護具 | `<svg viewBox="0 0 48 48" fill="none" stroke="#2B2F36" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M9 32Q9 13 24 13Q39 13 39 32Z" fill="#FFF1A8"/><path d="M5 32h38v5H5z" fill="#FFF1A8"/><path d="M24 13v8"/></svg>` |
| 水杯 | 補水、喝水 | `<svg viewBox="0 0 48 48" fill="none" stroke="#2B2F36" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 10h24l-3 32H15Z" fill="#D6E8FF"/><path d="M13.5 20h21"/></svg>` |
| 陽傘 | 遮陽、休息、躲陰涼 | `<svg viewBox="0 0 48 48" fill="none" stroke="#2B2F36" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M6 25Q6 7 24 7Q42 7 42 25Z" fill="#DAF2D0"/><path d="M24 25v13a4 4 0 0 0 8 0"/></svg>` |
| 盾牌＋打勾 | 受保護、安心、權益保障 | `<svg viewBox="0 0 48 48" fill="none" stroke="#2B2F36" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M24 5L39 11v11c0 10-6.5 17-15 21C15.5 39 9 32 9 22V11Z" fill="#DAF2D0"/><path d="M17 24l5 5 9-10"/></svg>` |
| 耳塞 | 搓耳塞、戴耳塞、聽力保護 | `<svg viewBox="0 0 48 48" fill="none" stroke="#2B2F36" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><rect x="15" y="6" width="18" height="36" rx="9" fill="#FFF1A8"/><path d="M19 17h10M19 24h10M19 31h10"/></svg>` |
| 耳朵 | 塞到位、聽、注意聽力 | `<svg viewBox="0 0 48 48" fill="none" stroke="#2B2F36" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M13 20C13 11 19 6 26 6S38 11 38 19c0 7-5 9-7 13-2 5-4 10-10 10-4 0-7-3-7-6Z" fill="#DAF2D0"/><path d="M21 21c0-4 2-7 5-7s5 2 5 5c0 3-3 4-4 7"/></svg>` |

畫了新圖示並在圖卡上使用後，**把它加進這張表**，之後的卡片就能重複使用。
