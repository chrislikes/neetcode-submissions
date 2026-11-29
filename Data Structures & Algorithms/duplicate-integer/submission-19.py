class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #our output can be TRUE or FALSE
        #our array is unsorted
        #our array CAN be empty 

        #create set to catch duplicate values/sets cannot have dupes
        hashset = set() 

        for numbers in nums:#O(n) iterating through elements of our array
            if(numbers in hashset):#if we have our number already stored inside of our/hashmap then it is a duplicate 
                return True
            hashset.add(numbers)#add current number to hashmap O(1)
        return False


        
