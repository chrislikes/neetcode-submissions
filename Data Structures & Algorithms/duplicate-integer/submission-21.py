class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if(len(nums) <=1):
            return False
        hashset = set()

        for numbers in nums:
            if(numbers in hashset):
                return True
            hashset.add(numbers)
        return False
        

        
