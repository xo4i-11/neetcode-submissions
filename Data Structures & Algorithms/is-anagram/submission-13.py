class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        s_count = [0] * 26
        t_count = [0] * 26

        for i in range(len(s)):
            s_count[ord(s[i])-ord('a')] +=1
            t_count[ord(t[i])-ord('a')] +=1
        
        if s_count == t_count:
            return True
        return False




"""
problem:
- 2 string: s and t

- return True if anagram
- return False otherwise


idea:
- there are 26 letter in an alphabet
- we use an array, each index represent a char (0=a, 1=b,...), since finding a char knowing its 
idx only cost O(1)

- if 2 word does not have the same number of char => not anagram => false
- we loop through every char in those 2 words:
    + we count the number of occurance of each char
- we compare if the 2 array are the same or not:
    + if not => false
    + else: true

- run time: O(N)
- space: O(N)
"""

def valid_anagram(s, t):
    if len(s) != len(t):
        return False
    
    s_count = []
    t_count = []

    for i in range(len(s)):
        s_count[ord(s[i])-ord('a')] +=1
        t_count[ord(t[i])-ord('a')] +=1
    
    if s_count == t_count:
        return True
    return False

    

    




























