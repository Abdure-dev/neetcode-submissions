from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k = len(s1)
        if k > len(s2):
            return False
        s1_count = Counter(s1)
        window = Counter(s2[:k])
        if s1_count == window:
            return True
        
        for i in range(len(s2) - k):
            arriving = s2[i + k]
            departing = s2[i]

            window[departing] -= 1
            window[arriving] += 1

            if s1_count == window:
                return True

        return False

        

        