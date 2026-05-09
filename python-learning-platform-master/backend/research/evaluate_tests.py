import sys
import os
from solutions_pool import (
    reference_solution, 
    buggy_abba_solution, 
    buggy_empty_string_solution, 
    buggy_naive_solution
)

# 加入上層目錄以引入 problem.py
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from problem import TEST_CASES

def run_evaluation():
    solutions = [
        {"name": "Reference (S+)", "func": reference_solution, "is_correct": True},
        {"name": "Buggy ABBA (S-1)", "func": buggy_abba_solution, "is_correct": False},
        {"name": "Buggy Empty (S-2)", "func": buggy_empty_string_solution, "is_correct": False},
        # S-3 暫不測，因為它有無窮迴圈風險
    ]

    print(f"--- 評估報告: 現有 {len(TEST_CASES)} 組測試案例 ---")
    
    for sol in solutions:
        passed_count = 0
        failed_cases = []
        
        for case in TEST_CASES:
            try:
                # 處理壓力測試 (a * 50000)
                input_str = case["input"]
                result = sol["func"](input_str)
                if result == case["expected"]:
                    passed_count += 1
                else:
                    failed_cases.append(case["index"])
            except Exception as e:
                failed_cases.append(f"{case['index']} (Error: {str(e)})")
        
        pass_rate = (passed_count / len(TEST_CASES)) * 100
        status = "PASS" if (sol["is_correct"] and pass_rate == 100) or (not sol["is_correct"] and pass_rate < 100) else "FAIL"
        
        print(f"[{status}] {sol['name']}:")
        print(f"  - 通過率: {pass_rate:.2f}% ({passed_count}/{len(TEST_CASES)})")
        if not sol["is_correct"] and pass_rate > 0:
            print(f"  - ⚠️ 警告: 錯誤解法逃脫了測試案例: {failed_cases[:5]}")
        elif sol["is_correct"] and pass_rate < 100:
            print(f"  - ❌ 錯誤: 正確解法在這些案例失敗: {failed_cases}")
    print("---------------------------------------")

if __name__ == "__main__":
    run_evaluation()
