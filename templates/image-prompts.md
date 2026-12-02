# 傻瓜生圖 Prompt

**用法**：照順序做。每一段灰色框框整段複製，貼到生圖工具就好。

- 第 1 張不用附圖。
- **第 2 張開始，每次都先上傳 `anan-reference.png`（第 1 張生出來的圖），再貼 prompt。** 這樣安安才會長得一樣。
- 生好的圖，照框框上方寫的檔名存到指定資料夾。

---

## 第 1 張：安安的長相（最重要，先做這張）

📁 存成：`assets/mascot/anan-reference.png`
📎 不用附圖

```
Character design sheet of a small cute robot mascot named AnAn, built from plastic toy bricks with visible round studs. Its dome-shaped head is a safety-yellow hard hat with a tiny green light on top. One big round dark-blue camera-lens eye with a white highlight, a small curved smile below. Short chubby white cylindrical body with an orange reflective stripe across the chest and a small green safety cross in the center. Two short brick arms with little clamp hands. Two short legs plus a small center wheel. Rounded edges, toy-like proportions. Show front view, side view, and back view, plus three small face expressions: happy, worried, determined. Plain white background. Flat vector illustration, educational comic style, bold dark outlines, flat colors, cute and friendly. No text, no letters, no logos.
```

👉 多生幾次，挑一張最喜歡的再往下做。

---

## ⚡ 懶人版：一張圖生出 6 個動作（可取代第 2～7 張）

📁 存成：`assets/mascot/anan-poses.png`（交給 Claude 裁成 6 個檔案）
📎 先上傳 anan-reference.png

```
Use the robot character in the attached image exactly as it looks. A pose sheet showing the same robot 6 times, arranged in a neat grid of 2 rows and 3 columns, with plenty of white space between each pose so they do not overlap. Top row, left to right: (1) pointing upward with one hand, cheerful, like explaining a tip; (2) raising one hand in a firm stop gesture while holding a round red stop sign with a white bar, serious; (3) giving a thumbs-up with a happy face and a small green check mark sparkle. Bottom row, left to right: (4) one hand on its chin, thinking, a small yellow light bulb above its head; (5) alarmed and panicked, both arms raised, small sweat drops; (6) waving hello with a friendly smile. Full body in every pose, same size, plain white background. Flat vector illustration, educational comic style, bold dark outlines, flat colors, cute and friendly. No text, no letters, no numbers, no logos.
```

👉 如果某個動作畫得不好，再用下面單張的 prompt 補生那一張就好。

---

## 第 2 張：安安指著上面（講重點用）

📁 存成：`assets/mascot/anan-point.png`
📎 先上傳 anan-reference.png

```
Use the robot character in the attached image exactly as it looks. Full body, the robot is pointing upward with one hand, cheerful expression, like explaining an important tip. Single character, centered, plain white background. Flat vector illustration, educational comic style, bold dark outlines, flat colors, cute and friendly. No text, no letters, no logos.
```

---

## 第 3 張：安安喊停（禁止事項用）

📁 存成：`assets/mascot/anan-stop.png`
📎 先上傳 anan-reference.png

```
Use the robot character in the attached image exactly as it looks. Full body, the robot raises one hand in a firm stop gesture and holds a round red stop sign with a white bar in the other hand, serious determined expression. Single character, centered, plain white background. Flat vector illustration, educational comic style, bold dark outlines, flat colors, cute and friendly. No text, no letters, no logos.
```

---

## 第 4 張：安安比讚（正確做法用）

📁 存成：`assets/mascot/anan-ok.png`
📎 先上傳 anan-reference.png

```
Use the robot character in the attached image exactly as it looks. Full body, the robot gives a thumbs-up with a happy expression, a small green check mark sparkle next to it. Single character, centered, plain white background. Flat vector illustration, educational comic style, bold dark outlines, flat colors, cute and friendly. No text, no letters, no logos.
```

---

## 第 5 張：安安在思考（小提醒用）

📁 存成：`assets/mascot/anan-think.png`
📎 先上傳 anan-reference.png

```
Use the robot character in the attached image exactly as it looks. Full body, the robot has one hand on its chin, thinking, with a small yellow light bulb floating above its head. Single character, centered, plain white background. Flat vector illustration, educational comic style, bold dark outlines, flat colors, cute and friendly. No text, no letters, no logos.
```

---

## 第 6 張：安安嚇一跳（錯誤示範用）

📁 存成：`assets/mascot/anan-panic.png`
📎 先上傳 anan-reference.png

```
Use the robot character in the attached image exactly as it looks. Full body, the robot looks alarmed and panicked with both arms raised and small sweat drops around its head, funny comic style. Single character, centered, plain white background. Flat vector illustration, educational comic style, bold dark outlines, flat colors, cute and friendly. No text, no letters, no logos.
```

---

## 第 7 張：安安揮手（封面、打招呼用）

📁 存成：`assets/mascot/anan-wave.png`
📎 先上傳 anan-reference.png

```
Use the robot character in the attached image exactly as it looks. Full body, the robot waves hello with a friendly smile. Single character, centered, plain white background. Flat vector illustration, educational comic style, bold dark outlines, flat colors, cute and friendly. No text, no letters, no logos.
```

---

## 第 8 張起：每張圖卡的情境大圖

每份 note 最下面的「插畫 prompt」就是這張卡的大圖 prompt，一樣**先上傳 anan-reference.png 再貼**。

例如「動火作業」：

📁 存成：`assets/illustrations/動火作業.png`
📎 先上傳 anan-reference.png

```
Use the robot character in the attached image exactly as it looks. Wide horizontal scene, 4:3 ratio, inside a chemical plant during maintenance. A worker wearing a welding face shield, gloves and a hard hat is welding a pipe, sparks flying. Nearby: a yellow-and-black safety barrier, a fire extinguisher, and a gas cylinder standing upright, chained to a wall rack, with a wrench left on its valve. The robot stands at a safe distance holding a handheld gas detector, checking the air before work, with a clipboard showing a signed permit. Cream background color. Flat vector illustration, educational comic style, bold dark outlines, flat colors, cute and friendly, clean composition. No text, no letters, no logos.
```
