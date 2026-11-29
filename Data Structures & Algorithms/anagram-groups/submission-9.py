class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        hashmap = {}

        for words in strs:
            alp = [0] *26
            for char in words:
                alp[ord(char) - ord('a')] +=1
            alp = tuple(alp)
            if(alp in hashmap):
                hashmap[alp].append(words)
            else:
                hashmap[alp] = [words]
        return list(hashmap.values())
