# CodeContests-O 測試案例優化工具

本工具集參考了 **CodeContests-O** 研究論文的核心概念：**「回饋驅動的迭代生成框架 (Feedback-Driven Iterative Framework)」**。目標是透過 AI 自動化提升專案中測試案例的「鑑別力 (Discrimination Power)」。

## 📂 檔案說明
位置：`backend/research/`

1. **`solutions_pool.py`**: 
   - 包含一個標準正確解法 ($S^+$) 及多個常見錯誤解法 ($S^-$)。
   - 這些解法是評估測試案例品質的基準。

2. **`evaluate_tests.py`**:
   - **功能**: 執行現有的 18 組測試案例，計算它們對錯誤解法的攔截率 (TNR)。
   - **用法**: `python3 backend/research/evaluate_tests.py`

3. **`refine_test_cases.py`**:
   - **功能**: 實作論文中的「回饋閉環」。當錯誤解法逃脫測試時，將「逃脫報告」傳給 AI，讓 AI 寫出產生器 (Generator) 來產出更刁鑽的測試案例，並自動驗證其有效性。
   - **用法**: `python3 backend/research/refine_test_cases.py` (需在 .env 設定 GROQ_API_KEY)

## 💡 整合邏輯
- **Stage 1 (Initial)**: 使用目前的 `problem.py` 作為起點。
- **Stage 2 (Execution & Feedback)**: 透過 `evaluate_tests.py` 收集哪些 Bug 沒被抓到。
- **Stage 3 (Refinement)**: 透過 `refine_test_cases.py` 產出強效案例，並手動/自動更新回 `problem.py`。

透過此流程，我們可以確保即便只有一題，該題目的測試品質也能達到「競賽級別」的嚴謹度。
