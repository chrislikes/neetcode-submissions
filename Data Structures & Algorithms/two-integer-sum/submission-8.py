class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
    #notes:
    #There is always an answer
    #return the smaller index first 
    #our list will always be =>2 

    #we can determine the required int for whatever int we are in in the list 
    #by finding the difference 
    #target-int = difference 
    #we add our list into a hashmap and use the difference index to find what value
    #makes up our target
    #we start by creating a hashmap then looping through our array
    #we find our difference then we check the hashmap
    #if it isnt there we go ahead and add our current vlaue and its index into our hashmap

        hashmap = {}

        for i, number in enumerate(nums):
            difference = target - number
            if(difference in hashmap):
                return [hashmap[difference],i] #since the "difference" would be inputted first into the hashmap
            else:
                hashmap[number] = i


           
