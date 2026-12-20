class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        answer = []
        numr = nums.sort()
        for k in range(len(nums)):
            i,j = 0, len(nums) - 1
            while i < j:
                sum = nums[k] + nums[j] + nums[i]
                if k !=j and k !=i and sum ==0:
                    lists = [nums[k],nums[j],nums[i]]
                    lists.sort()
                    if not lists in answer:
                        answer.append([nums[k],nums[i],nums[j]])
                if sum > 0:
                    j -= 1
                else:
                    i += 1
                
        return answer
                    

                



        