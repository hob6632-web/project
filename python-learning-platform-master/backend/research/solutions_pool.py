def reference_solution(s: str) -> int:
    """正確解法 (S+)：滑動視窗 + 雜湊表"""
    char_map = {}
    left = 0
    max_len = 0
    for right in range(len(s)):
        if s[right] in char_map:
            # 關鍵點：必須取 max，避免 left 往回跳
            left = max(left, char_map[s[right]] + 1)
        char_map[s[right]] = right
        max_len = max(max_len, right - left + 1)
    return max_len

def buggy_abba_solution(s: str) -> int:
    """錯誤解法 (S-1)：忘記用 max() 處理 left 往回跳的問題 (經典 abba bug)"""
    char_map = {}
    left = 0
    max_len = 0
    for right in range(len(s)):
        if s[right] in char_map:
            # 錯誤之處：沒有用 max(left, ...)
            left = char_map[s[right]] + 1
        char_map[s[right]] = right
        max_len = max(max_len, right - left + 1)
    return max_len

def buggy_empty_string_solution(s: str) -> int:
    """錯誤解法 (S-2)：未處理空字串，或邏輯導致空字串回傳 1"""
    if not s: return 1 # 故意寫錯
    char_map = {}
    left = 0
    max_len = 0
    for right in range(len(s)):
        if s[right] in char_map:
            left = max(left, char_map[s[right]] + 1)
        char_map[s[right]] = right
        max_len = max(max_len, right - left + 1)
    return max_len

def buggy_naive_solution(s: str) -> int:
    """錯誤解法 (S-3)：遇到重複就重頭開始，邏輯完全錯誤"""
    if not s: return 0
    max_len = 0
    current_chars = set()
    i = 0
    while i < len(s):
        if s[i] not in current_chars:
            current_chars.add(s[i])
            max_len = max(max_len, len(current_chars))
            i += 1
        else:
            current_chars = set()
            # 錯誤：應該從重複點的下一個開始，但這裡直接從當前開始
            # 會導致無窮迴圈或漏掉情況
            continue
    return max_len
