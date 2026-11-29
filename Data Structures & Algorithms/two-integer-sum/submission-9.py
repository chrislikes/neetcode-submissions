class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #notes/edgecases:
        #There is always an answer
        #We must have the smaller index fist
        #Our Nums Array's size is >=2
        
        #O(N) solution 
        #We create a hashmap to store the numbers that appear in our list and their indices
        #We loop through the List and for every iteration we check our current number and see what int is needed
        #to make our current number equal our target
        #EX: Target = 7, Nums[1,2,3,4,5], Iteration 1: Difference = 7-1. Which is 6
        #We would need the int "6" and add it to our current number, that being 1, to make 7 
        #Using this variable "difference" we can check our hashmap and see if that number exists within the hashmap
        #If it exists in our hashmap, which eventually it will, we can print out 
        #our current number's index within our loop
        #and the index/value stored at the "difference" key

        #We can either store the array within a hashmap/dict. immediately, or whilst looping through our array.
        #By storing our array immediately, we will techn. have a worst efficiency since it'll be O(N) worst & best case
        #By storing our array throughout iterations of our loop, we might find our answer in a shorter time
        #Either way worst case they will be identical, but the best case is capped for first solution

        hashmap = {}
        for i,number in enumerate(nums):
            difference = target - number
            if(difference in hashmap):
                return [hashmap[difference],i]
            hashmap[number] = i
        #We check whether the difference exists BEFORE inserting
        #our current number into the hashmap
        #This prevents us from using the same element twice, since if we add it first we might get a false positive
        #EX: nums=[3,2,3], Target = 6, 
        #Iteration 0/1:
        #Difference = 6-3 which is 3 
        #Difference = 3 
        #hashmap[3] = 0 
        #if(difference/3 in hashmap) 
        #return the index of difference/3 and our current iteration
        #we return [0,0] 
        #we can also avoid this by making our conditional check if the index of difference 
        #isnt our current index 


           
