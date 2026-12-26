class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) == 0:
            return []
        
        if len(strs) == 1:
            return [[strs[0]]]
        
        hashmap = defaultdict(list)

        for s in strs:
            count = [0] * 26

            for c in s:
                count[ord(c)-ord('a')] +=1
                
            hashmap[tuple(count)].append(s)
        
        return list(hashmap.values())
            







"""
problem:
- array: strs

- group all anagrams together into sublist

clarify:
- if empty array => return []
- if array only has 1 => return [["item"]]


idea:
- we use like a hashmap such that:
    + [1c, 1a, 1t] : [cat, act, tac]
    + key = an array count the number of occurance of letter in a word
    + value = an array store words with same anagram (value initially = [])


approach:
- we loop through each word:
    + for each word, we find the number of occurance of letter in that word and store in hashmap
    + if same anagram => append to the list
    + otherwise, create a new key, value pair

- finally, we add all those value to a list
"""
        