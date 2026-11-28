# 2026-11-27 · 文件裡的指令當成已驗證的指令

| Field | Value |
| --- | --- |
| 技能 | `pdd:visualize` |
| 階段 | Step 1.4 首次渲染四張圖 |
| 觸發者 | 自測（`ls *.png` 為空）——無用戶介入 |
| 反模式 | AP-012 |

## 一句話

技能文件寫好了一條渲染迴圈，我照抄執行。第一次跑完，四張 `.svg` 都在，**四張 `.png` 一張也沒有**；錯誤是 `error: unknown option '-w'`，被 `tail -3` 截在輸出裡。換成 `--width` 再跑一次，同樣被拒。第三次才去讀 `--help`：現行版本用 `--size <px>` 與 `-s <scale>`。

## Step 1 — 當時的指引

`skills/visualize/SKILL.md:118`（改動前）：

> `npx -y @mermaid-js/mermaid-cli -i "$f" -o "${f%.mmd}.png" -b white -w 1600`

同節還有一句：

> A file whose `%% source:` header is missing is skipped and reported; a loop that wrote no output is a failure, never a pass with a quiet exit code.

**當時的讀法**：「這條迴圈是上一次成功渲染後寫下的，所以它的參數形式在本機成立。」文件因此取得了一種「已跑過」的權威，而權威的來源是寫作的時刻，不是執行的時刻。

**形態**：誤導性規則（misleading rule）。缺口不在「要驗渲染輸出」——那句已經有了；錯的是被驗的那條指令本身。

## Step 2 — 反模式

```
### AP-012 · 文件裡的指令當成已驗證的指令

- 觸發：照抄技能文件裡的一條外部 CLI 指令去執行
- 錯誤動作：直接跑文件中的參數形式，未先以該工具的 `--help` 核對現行版本
- 為何看起來合理：那份指令是上一次成功執行後寫下的；「寫下」被讀成「已驗證」
- 正確動作：首次在本機執行該外部 CLI 前，先跑 `--help` 比對參數；不一致時改文件，不改判斷
- 可觀察徵兆：第一次執行即以上下文未預期的 unknown option 退出，產物只出現一半（svg 有、png 無）
- 來源：2026-11-27 `pdd:visualize` 首次在本機渲染
```

## Step 3 — 改進類別

**改進類別**：資訊改進

**未採用**：

- **提示改進**（在技能裡加一句「先跑 `--help`」）：那句話修的是**下一次的習慣**，修不到**這一份被下一輪複製的文件**；文件裡仍然躺著一條會失敗的指令，而技能的每一步都在鼓勵照抄。
- **代碼改進**：這一步沒有專案內的腳本參與，失敗的迴圈本身就是文件裡的 shell；把它搬進腳本會新增一個要維護的檔案，而缺陷不在腳本的行為。
- **流程改進**：單次、非結構性；沒有證據顯示這一步的次序本身會生產同類失敗。

## 落地

- `skills/visualize/SKILL.md` §1.4 的迴圈改為 `--size 1600 -s 2`，並在區塊內註明旗標隨版本變、先跑 `--help`；`version` 1.0.0 → 1.0.1
- 反模式索引新增 AP-012（`docs/retro/ANTI-PATTERNS.md`）
- 公開：`Uniterra-Solutions/pdd-software-development#7`（新 issue；草稿先經脫敏掃描，home 路徑、email、IPv4、sha、公司名與專案名皆無命中）

## 回歸判準

下次在本機首次以該工具渲染時，`--help` 的輸出在第一次渲染之前被讀過，第一次執行即產出 png；若再一次出現「第一次嘗試就以 unknown option 退出」，即判未修好。
