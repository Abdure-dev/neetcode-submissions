class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [0] #indices of days still waiting
        result = [0]*len(temperatures)

        for i, val in enumerate(temperatures):
            while stack and val > temperatures[stack[-1]]:
                top_index = stack.pop()
                result[top_index] = i - top_index
            
            stack.append(i)
        return result



        