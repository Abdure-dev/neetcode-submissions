from collections import Counter,defaultdict

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t and len(t) > len(s):
            return ""
        need = Counter(t)
        required = len(need)

        window = defaultdict(int)
        have = 0
        left = 0

        best_len = float('inf')
        best_start = 0

        for right in range(len(s)):
            c = s[right]
            window[c] += 1
            if c in need and window[c] == need[c]:
                have += 1

            while required == have:
                if right - left + 1 < best_len:
                    best_len = right - left + 1
                    best_start = left
                out = s[left]
                window[out] -= 1
                if out in need and window[out] < need[out]:
                    have -= 1
                left += 1
        return "" if best_len == float('inf') else s[best_start: best_start + best_len]


            

            
        