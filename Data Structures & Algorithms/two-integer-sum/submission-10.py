class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}


        for i,numbers in enumerate(nums):
            difference = target - numbers
            if(difference in hashmap):
                return [hashmap[difference],i]
            else:
                hashmap[numbers] = i