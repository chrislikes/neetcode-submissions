class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashset = set()

        for numbers in nums:
            if(numbers in hashset):
                return True
            hashset.add(numbers)
        return False
        

        
