class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        countOfCharS = {}
        countOfCharT = {}

        for char in s:
            if(char in countOfCharS):
                countOfCharS[char] +=1
            else:
                countOfCharS[char] = 1
        for char in t:
            if(char in countOfCharT):
                countOfCharT[char] +=1
            else:
                countOfCharT[char] = 1
        return countOfCharT == countOfCharS
