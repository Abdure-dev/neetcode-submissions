class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        count =0
        i = 1
        j = 0
        while i < len(nums):
            if nums[i] !=nums[i-1]:
                nums[j] = nums[i-1]
                count +=1
                j +=1
            i += 1
        nums[j] = nums[i-1]
        count += 1
        return count






        





        