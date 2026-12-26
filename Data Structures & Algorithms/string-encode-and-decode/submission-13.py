class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) == 0:
            return ""
        res = ""
        for s in strs:
            length = len(s)
            res  += str(length) + "#" + s
        
        return res


    def decode(self, s: str) -> List[str]:
        if len(s) == 0:
            return []

        res = []
        l = 0    

        while l< len(s):
            r = l
            while s[r] != "#":
                r += 1
            
            length = int(s[l:r])
            word = s[r+1 : r+1+length]
            res.append(word)
            l = r + 1 + length

        return res






"""
problem:
- do the encode and decode

approach:

1. Encode
- given ["hello", "world"]
- return "5#world5#world" (length#string)

edge case:
if empty, return ""


2. decode

edge case:
6#he#llo5#world

approach:
- we need a ptr to track our current location and another ptr to move forward
- we will do a fast slow ptr: l, r
- we loop through the whole string:
    + while we have not reach the # yet => we move r until reach # => found the left
    + after found the length, the actually word = [r+1 : r+1+length]






"""