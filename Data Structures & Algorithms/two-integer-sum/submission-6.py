class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i,n in enumerate(nums):
            hashmap[n] = i

        for i,numbers in enumerate(nums):
            difference = target - numbers
            if(difference in hashmap and hashmap[difference] != i):
                return [i,hashmap[difference]]