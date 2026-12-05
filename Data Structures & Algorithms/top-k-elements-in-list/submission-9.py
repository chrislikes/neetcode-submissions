class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #K = top K values to print
        #EX: nums = [1,2,2,3,3,3], k = 2. Most freq. is 2 and 3
        #Order does not matter in the output 
        #There is always going to be atleast 1 K and 1 number in our array
        hashmap = {}
        output = []

        for numbers in nums:
            if(numbers in hashmap):
                hashmap[numbers] += 1
            else:
                hashmap[numbers] = 0

        outputArray = [[v,k] for k,v in hashmap.items()]

        outputArray.sort()
        
        for i in range (k):
            p = len(outputArray) -1 - i
            output.append(outputArray[p][1])
        return output

        



       