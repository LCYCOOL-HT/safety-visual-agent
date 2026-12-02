// 把 html/ 裡的圖卡輸出成 PNG。
// 用法：node scripts/render.js [--scale 3.125] [--out png] html/動火作業.html ...
// scale 3.125 → 794×1123 的 A4 版面輸出成 2481×3509（約 300 dpi）
const path = require("path");
const fs = require("fs");
const { chromium } = require("playwright");

(async () => {
  const args = process.argv.slice(2);
  let scale = 3.125, outDir = path.join(__dirname, "..", "png");
  const files = [];
  for (let i = 0; i < args.length; i++) {
    if (args[i] === "--scale") scale = parseFloat(args[++i]);
    else if (args[i] === "--out") outDir = path.resolve(args[++i]);
    else files.push(path.resolve(args[i]));
  }
  if (!files.length) { console.error("請指定要輸出的 HTML 檔"); process.exit(1); }
  fs.mkdirSync(outDir, { recursive: true });

  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1700, height: 1200 }, deviceScaleFactor: scale });
  for (const f of files) {
    await page.goto("file:///" + f.replace(/\\/g, "/"));
    await page.evaluate(() => document.fonts.ready);
    await page.waitForLoadState("networkidle").catch(() => {});
    // HTML 圖卡截 .card；SVG 插畫截整張 svg
    const card = await page.$(f.endsWith(".svg") ? "svg" : ".card");
    // 檢查內容有沒有超出 A4
    const overflow = await card.evaluate(el => el.scrollHeight - el.clientHeight);
    const out = path.join(outDir, path.basename(f, path.extname(f)) + ".png");
    await card.screenshot({ path: out });
    console.log(`${path.basename(out)}${overflow > 0 ? `  ⚠️ 內容超出 ${overflow}px` : ""}`);
  }
  await browser.close();
})();
