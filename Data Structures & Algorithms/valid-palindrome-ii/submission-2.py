class Solution:
    def validPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) -1
        def isvalindrom(left:int, right:int)->bool:
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True
        while left < right:
            if s[left] != s[right]:
                return (isvalindrom(left +1, right) or isvalindrom(left,right -1))
            left += 1
            right -= 1
        return True


        