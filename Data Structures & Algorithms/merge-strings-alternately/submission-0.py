class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        left1, left2 = 0, 0
        output = ""

        while left1 < len(word1) or left2 < len(word2):
            if left1 <len(word1):
                output += word1[left1]
                left1 +=1
            if left2 < len(word2):
                output += word2[left2]
                left2 += 1
        
        return output


        