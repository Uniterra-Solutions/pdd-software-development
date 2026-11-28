# 2026-11-29 · 用檢查代替判斷

| Field | Value |
| --- | --- |
| 技能 | `pdd:plan`、`pdd:decompose`、`pdd:review`、`pdd:implement` |
| 階段 | 對本 plugin 全部技能的審查（非某一個計畫的執行期） |
| 觸發者 | owner：「要求架構必須有程式化的驗證方式，但軟件架構這玩意本身就是主觀的，程式化驗證跟不上架構演進的速度還增加維護者的負擔」 |
| 反模式 | AP-013 |

## 一句話

方法論的內核是對的：驗收物件決定任務類別、沒有負對照的比較不算證明、期望值必須獨立於被測實作。錯的是把它們的**強制形式**一律寫成可執行檢查——於是「這個 seam 放對了沒有」被迫用一個腳本回答，而腳本只能回答它的措辭。

## Step 1 — 當時的指引

`skills/plan/SKILL.md:34`（修正前）：

> **Architectural requirement** … **The code obeys the architecture itself**, decided by an executable architecture check, not by a test

以及 `skills/plan/SKILL.md:231`：

> An architectural requirement must be checkable. Rule, scope, violation appearance and check — with any one of the four missing it is an opinion, not a requirement.

兩句合起來的讀法是：沒有腳本就沒有架構需求。於是一條規則的可接受性，取決於它能否被機械判定——而不是取決於它是否為真、是否被讀懂。

## Shape

**形狀**：誤導性規則（misleading rule）

`DESIGN.md` §2 本來留了逃逸口：「where neither can decide, the process says so and routes the judgement to review」。§9.2 也承認「layering intent, and whether a seam is in the right place remain review-only」。但 plan 把判不了的情況判成「opinion」，review 的架構軸把它判成 `fail`。設計留的門，實作封死；封死的理由寫在句子裡，讀起來像嚴格。

同一個讀法在別處出現四次：`ceil(n/3)` 稽核（數量代替風險）、`count > 0`（閾值代替執行量）、task file 的 hash 對照（元資料代替 delta）、「the checker」被引用七次而不存在（權威指派給不跑的機器）。它們的共同形狀是：**把一個判斷包裝成一個可勾選的物件**。

## Step 2 — 反模式

```
### AP-013 · 用檢查代替判斷

- 觸發：一條規則的內容是主觀的（位置、職責切分、抽象是否值得），卻被要求以可執行檢查作為接受條件
- 錯誤動作：為它寫腳本，或以綠燈代替接受；寫不出腳本時把它判為「不是需求」
- 為何看起來合理：可執行讀起來嚴格，主觀讀起來心軟；而方法論其餘部分確實靠可執行檢查成立，於是推廣成全稱
- 正確動作：先問命令能否判定——能則 C（檢查），不能則 J（一句裁決＋會讓它失敗的觀察）；不得用腳本冒充判斷
- 可觀察徵兆：某檢查的內容是宣告的重述；改架構要先改檢查；檢查因兄弟任務變紅而被要求放寬
- 來源：2026-11-29，本 plugin 的形式主義審查
```

不同任務測試：任何「以自動化取代專業判斷」的場合都認得自己——一個 lint 取代 code review、一個覆蓋率數字取代設計評審、一份 checklist 取代驗收。它不提這個計畫或這一天。

## Step 3 — 選一類

**改進類別**：流程改進

**未採用**：`提示改進`（原候選是一句「架構不必總有腳本」，寫進 plan 即可）；`資訊改進`（事實已在 DESIGN §2、§9.2，是實作沒有跟上）；`代碼改進`（沒有腳本說謊，是規則本身錯位）。

**為何提示改進不夠**（流程改進的舉證義務）：這條信念被實例化在九個檔案、兩道 gate、兩張 verdict 表與一個 Workflow B 的入口 clause 裡。一句寫在 plan 的話到不了 decompose 的類別表、review 的裁決表與 `workflow-b.md` 的 clause 2；而本 repo 自己記錄過的失敗模式正是「同一條規則寫在兩處，讀者跟著最後讀到的那一份走」（`decompose:349`、AP-004）。否證這句提示的觀察很明確：只要任何一個 downstream 檔案仍要求「every `REQ-A` 有 check」，把它寫進 plan 就只是製造第二份說法。

## 落地

1. `plan`：需求表拆成 `REQ-A-C`（約束，命令可判）與 `REQ-A-J`（判斷，一句裁決＋會讓它失敗的觀察）；§7 兩份模板；「must be checkable」改為「must be decidable — by a command or by a ruling」；Verification 項與 pitfall 同步。2.1.0 → 2.2.0
2. `decompose`：需求→任務對照加 J 列（migration/removal，無 C task）；guard gate 只在有 `REQ-A-C` 時要求 C；§8 稽核改由 seam 邊界驅動並刪 `ceil(n/3)`；`TASK.md` 的 `Reversible` 改 `Checkpoints`；`task-verification`／`task-migration` 的 C/J 分流。6.0.0 → 7.0.0
3. `review`：架構軸的 pass 條件涵蓋 C 與 J；J 的裁決加標註 `judged, not checked`；review unit 由「≤3 tasks」改為「一條 flow 或一個 module」。2.4.0 → 2.5.0
4. `implement`：驗收表加「migration serving a `REQ-A-J`」；guard gate 同上；Workflow B clause 2 改為「無 `REQ-A-C`」；刪全部 task file hash 對照與 property-based 殘留語彙；免責式數值上限（≤3 slices）刪除。3.0.1 → 3.1.0
5. `explain`／`study`／`archive`：清點數量不再當完整性 gate；六個 count 收斂為覆蓋維度；archive 以 supersession chain 分批；七處「the checker」改為實際動作。各自 patch 版號遞增。
6. `DESIGN.md` §3／§5.2／§5.5／§9.2 補上 C/J 的理由與被移除的形式；`plugin.yaml` 1.14.0 → 1.15.0。

## 回歸判準

下一個帶架構需求的計畫裡，至少出現一個 `REQ-A-J`，其驗收是一句裁決加一個 falsifier，且**沒有**任何腳本為它而寫；review 對它寫 `judged, not checked`。

若下一個架構需求仍然先問「要寫哪個 check」，或某個 `REQ-A-C` 的檢查內容是宣告的重述，代表這條句子沒有被讀到——那時才升級為資訊改進（把 C/J 的判別寫進 PRD 模板的註解）。
