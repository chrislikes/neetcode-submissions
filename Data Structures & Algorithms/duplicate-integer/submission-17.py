class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if(len(nums) == 1):
            return False
        nums.sort()

        for index, number in enumerate(nums):
            if (index > 0 and number == nums[index-1]):
                return True
        return False


        
