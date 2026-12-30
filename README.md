# An Introduction to the Finite Element Method

J. N. Reddy，第三版國際版，2006。主檔為 main.tex，排版結果為 main.pdf，共 759 頁。原稿止於原書第 755 頁，未附目錄所列的索引。逐章校對及原書疑點見 [PROOFREADING.md](PROOFREADING.md)。

## 閱讀和對照

在專案資料夾中開啟 [compare.html](compare.html)，左右欄分別顯示原掃描頁及重排版。可用方向鍵翻原稿，右欄另有翻頁鍵及放大按鈕。搜尋支援原書頁碼、公式、圖、表、例題、習題和程式框，例如「頁 725」「14.2.47a」「圖 13.4.7」「表 3.2.1」「例 8.3.1」「題 5.8」「Box 7.3.1」。若同號有多筆，選取所需頁碼。頁碼以 1 起算。

- [proof/pages.tsv](proof/pages.tsv) 列出每頁的原稿掃描序號、印刷頁碼、重排 PDF 實體頁碼範圍與原始碼行號。重排後段落可跨頁，圖表也可能移到前後頁。選取對照頁上方的編號即可跳到圖表或公式。
- [proof/chapters.tsv](proof/chapters.tsv) 與 [proof/sections.tsv](proof/sections.tsv) 提供章節起點。其他對照表為 [公式](proof/equations.tsv)、[圖](proof/figures.tsv)、[表](proof/tables.tsv)、[例題、習題與程式框](proof/items.tsv)。
- 第 1 頁由 cover.tex 繪製，背面留白。扉頁、出版資料與作者介紹見 publication.tex，序言見 preface.tex。目錄自動產生並依原書分成七頁，頁碼使用重排版。正文從 PDF 第 17 頁開始。
- 正文為 chapter1.tex 至 chapter14.tex。figures/ 內有 408 份可編輯的 TikZ 檔，含 389 張編號圖、14 張表內小圖、3 張未編號圖和 2 個出版標誌。書中使用 \bookfig 或直接以 \input 引用。修改圖後可只編譯對應章節。

## 重新編譯

在資料夾執行下列命令。全書只需 Tectonic，首次執行可能需連線取得 TeX 套件。純排版不需要 Python、原稿或已編譯的封面。

~~~sh
tectonic --keep-logs --keep-intermediates main.tex
~~~

單章編譯另需 Python 3，輸出在 build/ 中。單章的頁碼由 1 開始。front 是前置頁預覽，完整目錄請看全書版。

~~~sh
python tools/chapter.py 7
python tools/chapter.py front
~~~

## 重建對照工具

原始碼壓縮包包含全部排版源碼、數值驗算程式、校對紀錄、對照頁和 TSV。為了節省空間，原掃描 PDF、頁面影像及編譯產物均未打包。若在解壓後的副本中使用並排對照功能，將原書 PDF 放在同一資料夾，保持檔名 An Introduction to the Finite Element Method.pdf。先按上方命令保留編譯中間檔，再執行以下命令。

~~~sh
python -m pip install pymupdf
python tools/proofs.py
python tools/render.py old new
~~~

若只修改排版，影像可只更新 new。tools/proofs.py 核對原頁定位、目錄和書籤、編號式與圖表的頁面及繪圖檔引用。調整結構或更換原稿後，須重新檢查原頁標記和跨頁對應。其他 Python 程式供數值驗算或重建部分曲線使用，另需 NumPy、SciPy、SymPy、ContourPy。部分程式會覆寫相應圖檔，請在工作副本執行。此次使用 Python 3.12。
