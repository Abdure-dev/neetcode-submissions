class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        for pos,sped in sorted(zip(position,speed),reverse=True):
            time = (target-pos)/sped
            if stack and time <= stack[-1]:
                continue
            else:
                stack.append(time)
        return len(stack)
        