class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #One solution is sorted the words and comparing their value then
        #O(nlogn) solution due to the sorting algo(P.S ITS LIKE M + NLOG N)
        #lets create a hashmap to store key value pairs. 
        #Our key being a character in the alphabet whilst our value is the amount of times 
        #it appears in our strings seperatly ofc

        #we will keep seperate counts with two seperate hashmaps for each word 
        countS = {}
        countT = {}

        #next we iterate through our words individually 
        for char in s:
            if(char in countS): #we count the freq. of our char in our given word
                countS[char] += 1
            else:
                countS[char] = 1 #if it is the first time we enco. our char we add it to the set with V of 1
        for char in t:
            if(char in countT):
                countT[char] += 1
            else:
                countT[char] = 1
        return countT == countS #return the boolean value of this statement

        #our TC being O(n+m) n being the len. of s and m being len. of t

