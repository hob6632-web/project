import sys
import os
import json
import asyncio
import subprocess
from solutions_pool import reference_solution, buggy_abba_solution, buggy_empty_string_solution

# 加入上層目錄
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from ai import client
from problem import TEST_CASES

def get_feedback_report():
    """階段二：執行與回饋收集"""
    report = {
        "correct_sol": "reference_solution",
        "buggy_sols": [
            {"name": "Buggy ABBA", "escaped_cases": []},
            {"name": "Buggy Empty", "escaped_cases": []}
        ]
    }
    
    for case in TEST_CASES:
        input_val = case["input"]
        expected = case["expected"]
        
        # 測試 ABBA Bug
        if buggy_abba_solution(input_val) == expected:
            report["buggy_sols"][0]["escaped_cases"].append(input_val)
            
        # 測試 Empty Bug
        if buggy_empty_string_solution(input_val) == expected:
            report["buggy_sols"][1]["escaped_cases"].append(input_val)
            
    return report

async def refine_with_ai(report):
    """階段三：回饋引導優化"""
    prompt = f"""
你是一個高級測試工程師，正在協助優化 LeetCode #3 (Longest Substring Without Repeating Characters) 的測試案例。

【目前狀況】
目前的 18 組測試案例中，有些錯誤解法竟然能通過！
1. Buggy ABBA 解法：當重複字元出現在當前視窗左側之前時，它會錯誤地移動視窗左界。
   - 逃脫案例包含: {report['buggy_sols'][0]['escaped_cases'][:5]}
2. Buggy Empty 解法：對空字串回傳 1 而不是 0。

【任務】
請寫一個 Python 函式 `generate_new_cases()`，產出 5 組能精準抓出上述錯誤的測試案例。
每個案例必須是 dict 格式: {{"input": "...", "expected": ...}}

【要求】
1. 針對 ABBA bug，請產生重複字元在較遠位置的字串（例如 "abba", "tmmzuxt" 的變體）。
2. 只輸出 Python 程式碼，不要有任何解釋。
3. 程式碼必須可以直接執行並列印出 JSON 陣列。
"""
    
    print("正在請求 AI 生成優化案例...")
    try:
        completion = await client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
        )
        # 這裡簡化處理，假設 AI 只回傳 code
        code = completion.choices[0].message.content
        return code
    except Exception as e:
        print(f"AI 請求失敗: {e}")
        return None

def run_generated_code(code):
    """執行 AI 生成的程式碼並獲取結果"""
    # 清理 markdown 標籤
    clean_code = code.replace("```python", "").replace("```", "").strip()
    
    with open("temp_generator.py", "w") as f:
        f.write(clean_code)
    
    try:
        result = subprocess.check_output(["python3", "temp_generator.py"], text=True)
        return json.loads(result)
    except Exception as e:
        print(f"執行產生器失敗: {e}")
        return []

async def main():
    report = get_feedback_report()
    print("--- 初始回饋報告 ---")
    print(f"ABBA Bug 逃脫案例數: {len(report['buggy_sols'][0]['escaped_cases'])}")
    
    ai_code = await refine_with_ai(report)
    if ai_code:
        new_cases = run_generated_code(ai_code)
        print(f"成功生成 {len(new_cases)} 個新案例！")
        
        # 驗證新案例的鑑別力
        print("\n--- 驗證新案例 ---")
        for i, case in enumerate(new_cases):
            inp = case["input"]
            exp = case["expected"]
            passed_correct = reference_solution(inp) == exp
            passed_buggy = buggy_abba_solution(inp) == exp
            
            status = "✅ 強效案例 (抓到 Bug)" if passed_correct and not passed_buggy else "❌ 無效案例"
            print(f"案例 {i+1}: {inp[:20]}... -> {status}")

if __name__ == "__main__":
    asyncio.run(main())
