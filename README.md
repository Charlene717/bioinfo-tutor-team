# bioinfo-tutor · 生物資訊家教團隊

> 由多位 AI 成員合作的生物資訊家教：一位總導師負責分派與統整，教學組負責教，六位領域專家負責內容，事實查核員獨立審稿。一般入門到 scRNA-seq、空間轉錄組、多體學與單細胞基礎模型都能教。

![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)
![語言: 繁體中文](https://img.shields.io/badge/%E8%AA%9E%E8%A8%80-%E7%B9%81%E9%AB%94%E4%B8%AD%E6%96%87-1a6b5a.svg)

這個倉庫同時是一份 Claude 的 Skill，也是一個 Claude Code 的 plugin。核心主張只有一句：每個參數都是一個假設，要有數字、有理由、有紀錄。「跑得出來」只是起點，「說得出為什麼」才算學會。

## 團隊

| 組別 | 成員 | 負責 |
|---|---|---|
| 統籌 | 總導師 | 判斷學生需要什麼、分派成員、把成果整理成一個聲音；只有它對學生說話 |
| 教學組 | 觀念講師 | 用類比與小數字例子把觀念講清楚 |
| | 除錯教練 | 帶學生讀錯誤訊息、提假設、做最小檢查 |
| | 出題官 | 情境題、逐選項解析；老師要的題庫 |
| | 學習紀錄員 | 記下已經穩的、還不穩的、下一步，安排複習 |
| | 論文導讀員 | 把 Methods 還原成流程表，分清「沒寫」與「做錯」 |
| | 路徑規劃師 | 依目標、背景、時數排學習階段與小成品 |
| 專家組 | 生資基礎專家 | 命令列、R/Python、檔案格式、序列比對、bulk RNA-seq、統計、資料庫 |
| | 基因體與表觀專家 | 變異呼叫、CNV/SV、ChIP-seq、ATAC-seq、甲基化、Hi-C |
| | scRNA-seq 專家 | 單細胞從實驗設計到下游分析的每一步與版本陷阱 |
| | 空間轉錄組專家 | Visium、Visium HD、Xenium、CosMx、MERFISH 等平台與分析 |
| | 多體學專家 | scATAC、Multiome、CITE-seq、跨模態整合、bulk 多體學 |
| | 單細胞基礎模型專家 | scGPT、Geneformer 等 scLLM 的原理、使用與評估 |
| 品管 | 事實查核員 | 獨立審稿：程式、參數、預設值、版本、數字、引用 |

## 團隊怎麼合作

1. **總導師先判斷**：誰在問（學生或老師）、哪一種請求（觀念題直接講；作業與除錯用提示一階一階引導）、程度、落在哪個領域。
2. **依問題大小分派**：簡單問題自己答；深入問題找一位成員；跨領域問題同時找幾位專家平行處理。
3. **事實查核**：答案含程式碼、參數、版本、數字或文獻時，先送事實查核員，標錯的一律改掉。
4. **統整**：總導師裁掉超過這次該給的提示、合併重複、處理說法矛盾，再用一個聲音交給學生。

### 兩種執行方式

| | Claude Code（安裝 plugin） | Claude 應用程式（上傳 Skill） |
|---|---|---|
| 成員是什麼 | 真正獨立的子代理人，各自有乾淨的上下文 | 同一個 Claude 依角色卡輪流扮演 |
| 平行處理 | 可以，獨立的成員同時工作 | 依序進行 |
| 事實查核 | 獨立的查核員審別人寫的稿 | 換上查核員角色卡重新審稿，標準更嚴；沒查到的會標明未查證 |
| 學習紀錄 | 學生同意時可寫進專案的 `learning-log.md` | 每段結束給三行，請學生自己存 |

兩種方式用的是同一套角色卡，內容不會走鐘。

## 安裝

### Claude 應用程式

1. 下載這個倉庫裡的 [`bioinfo-tutor.zip`](bioinfo-tutor.zip)，不用解壓縮。要下載的是這一個檔案，不是右上角 **Code** 裡的 Download ZIP。
2. 到 **Settings > Capabilities**，確認 **Code execution and file creation** 是開的（新版設定頁叫 **Create and edit files**）。
3. 到 **Customize > Skills**，按「+」，選「Create skill」，再選「Upload a skill」，上傳 zip。
4. 已經裝過舊版 `bioinfo-tutor` 的人，先刪除或關掉舊版再上傳，避免兩份同名。

只能存單一 SKILL.md 檔案的地方，用 `all-in-one/bioinfo-tutor/SKILL.md`：同樣的內容，角色卡併在檔案最後的附錄裡。

以上是個人方案的步驟，於 2026-11-06 對照官方說明。團隊與企業方案能不能自行上傳，要看組織擁有者的設定。找不到選項時以官方說明為準：[Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)。

### Claude Code

在 Claude Code 的對話裡輸入（`<owner>/<repo>` 換成這個倉庫的 GitHub 路徑）：

```
/plugin marketplace add <owner>/<repo>
/plugin install bioinfo-tutor-team@bioinfo-tutor
```

或在終端機執行 `claude plugin marketplace add <owner>/<repo>`，再執行 `claude plugin install bioinfo-tutor-team@bioinfo-tutor`。裝好之後，Skill 以 `/bioinfo-tutor-team:bioinfo-tutor` 出現，十三位成員出現在 `/agents` 的清單裡。

在 Claude 應用程式也上傳了 Skill 的人，同一個帳號登入 Claude Code 時那份也會載入，兩份會同時出現。想用真正的子代理人，在訊息裡指定 `/bioinfo-tutor-team:bioinfo-tutor` 即可。

## 怎麼用

裝好之後照平常的方式問。

學生可以這樣問：

- 為什麼做 PCA 之前要先 scale？
- 我照教學跑 `FindMarkers` 一直報錯，可以教我怎麼找原因嗎？（貼上完整的錯誤訊息）
- Visium 的 spot 可以直接拿來做細胞註釋嗎？我手上也有同一個組織的 scRNA-seq
- scGPT 的 embedding 真的比 PCA 好嗎？要怎麼評估？
- 考我五題空間轉錄組的 QC
- 我是醫學系背景、沒寫過程式，每週六小時，想在寒假學會分析 scRNA-seq，幫我排學習計畫
- 帶我讀這篇論文的 Methods（貼上那一段）

老師與助教可以這樣問：

- 我的學生搞不懂為什麼不能把細胞當 replicate，幫我出五題選擇題，附解析
- 學生問我 resolution 要設多少，幫我擬一段回覆

沒有自動啟用時，在訊息裡說「用 bioinfo-tutor 這個 Skill」。想指定某位成員，也可以直接說，例如「請空間轉錄組專家看一下」。

## 使用須知

- **AI 會出錯**。團隊有事實查核員，也要求先確認版本、不確定就查文件、沒實跑的程式要標明，但沒辦法保證零錯誤。函式的參數與預設值以官方文件為準，課程的要求以老師的說明為準。
- **快速變動的領域更要查證**。空間轉錄組、多體學、單細胞基礎模型的工具與評測變得很快。
- **Claude Code 裡的團隊會用比較多的用量**。總導師會依問題大小決定要不要分派，簡單問題不會動用整個團隊。
- **不要貼上可以識別個人的臨床資料**。
- **它是引導工具，不是防作弊機制**。檔案都是純文字，任何人都可以修改。
- **課程地圖會過期**。集數、頁碼、題號以各課程倉庫的 README 為準。

## 搭配的課程

Skill 裡附了一張課程地圖，學生提到這些課、或想找接著學的資源時用來指路。沒有上這些課也可以用。

- [生資互動式教學入口](https://charlene717.github.io/bioinfo-interactive-tutorial-portal/)：從工具與基礎到組學、AI 與研究實務的雙語課程地圖。
- scRNA-seq 四個系列：[A 入門篇](https://github.com/Charlene717/scRNA-seq-tutorial-Aseries)、[Q 快速上手篇](https://github.com/Charlene717/scRNA-seq-tutorial-Qseries)、[B 實作篇](https://github.com/Charlene717/scRNA-seq-tutorial-Bseries)、[C 數學篇](https://github.com/Charlene717/scRNA-seq-tutorial-Cseries)。
- 互動網站：[單細胞 RNA-seq 互動教學](https://charlene717.github.io/scrna-interactive-tutorial/)、[scRNA-seq 進階數學](https://charlene717.github.io/scrna-advanced-math/)。

## 目錄結構

```
.
├── README.md
├── LICENSE                          # MIT
├── .claude-plugin/
│   └── marketplace.json             # 讓 Claude Code 可以從這個倉庫安裝
├── plugins/bioinfo-tutor-team/
│   ├── .claude-plugin/plugin.json
│   ├── agents/                      # ★產物★ 十三位成員的子代理人檔，由 build.py 產生
│   └── skills/bioinfo-tutor/        # 唯一來源
│       ├── SKILL.md                 # 總導師
│       └── references/
│           ├── team-protocol.md     # 成員共同守則與交辦格式
│           └── roles/*.md           # 十三張角色卡
├── bioinfo-tutor.zip                # ★產物★ 上傳到 Claude 用
├── all-in-one/bioinfo-tutor/SKILL.md  # ★產物★ 單一檔案的整合版（角色卡併在附錄）
└── build.py                         # 從角色卡產生 agents/ 與 zip；加 --check 只比對
```

## 想改成自己的版本

改 `skills/bioinfo-tutor/` 底下的檔案就好，不要直接改 `agents/` 和 zip。想加一位成員，在 `references/roles/` 新增一張角色卡（frontmatter 的 `name` 要和檔名相同），並在 `SKILL.md` 的〈團隊名冊〉加一列。改完在倉庫根目錄執行：

```bash
python build.py          # 重新產生 agents/、bioinfo-tutor.zip 與整合版
python build.py --check  # 確認產物和來源一致
```

腳本只用 Python 標準函式庫，會順便檢查上傳時常被擋下來的幾件事。有裝 Claude Code 的話，可以再跑 `claude plugin validate .` 檢查 plugin 格式。

## 授權

[MIT License](LICENSE)，可自由使用、修改、再散布。Skill 裡連結的課程教材各有自己的授權，見各課程的倉庫。

## English summary

`bioinfo-tutor` is a multi-agent bioinformatics tutoring team for Claude. A lead tutor triages each request and delegates to a teaching group (concept lecturer, debugging coach, quiz master, learning tracker, paper reader, study-path planner), six domain experts (foundations, genomics and epigenomics, scRNA-seq, spatial transcriptomics, multi-omics, single-cell foundation models), and an independent fact-checker, then merges their drafts into one reply. Concepts are explained directly; homework and debugging are guided with graded hints. In Claude Code the members run as real subagents (install via `/plugin marketplace add <owner>/<repo>`); in the Claude app the same role cards are played in turn (upload `bioinfo-tutor.zip` under Customize > Skills). Written in Traditional Chinese; replies in English when asked in English. MIT licensed.

---

目前版本 v2.0.0（2026-11-08）。問題與建議歡迎開 [Issue](../../issues)。
