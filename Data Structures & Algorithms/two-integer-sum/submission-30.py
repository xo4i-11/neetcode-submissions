class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #storing them in an hashmap, key is the value in the list and value is the idx
        hashmap={}
        
        for i in range (len(nums)):
            hashmap[nums[i]]=i
        
        # we can loop through the whole list
        #for each elem in the list, we gonna find if diff=target-elem is in the hashmap or not
        #if yes,return the [min(i,nums[i]),max(i,nums[i])]

        for j in range (len(nums)):
            diff=target- nums[j]
            
            if(diff in hashmap and hashmap[diff]!=j):
                return [min(j, hashmap[diff]), max(j, hashmap[diff])]
        
        return []

            

"""
problem:
    - given an array: nums
    - given an int: target

    - return indices i and j that sum = target
    - i != j
    - only has exactly 1 valid pair

edge case:
- empty array => return []
- not found => []
- len = 1 => []

approach:
    - we need indices => use an hashmap:
        + key = num
        + val = idx
    
    - we loop thru the array, store the num:idx pair
    - we loop thru the array again:
        + remain = target - num
        + if remain in the array => found
        + otherwise, continue
    
    return the array
        
"""

def two_sum(nums, target):
    if len(nums) <= 1:
        return []
    
    hashmap = {}

    for i in range(len(nums)):
        hashmap[nums[i]] = i
    
    for j in range(len(nums)):
        curr = nums[j]
        remain = target - curr
        
        if remain in hashmap and hashmap[remain] != j:
            return [min(hashmap[remain], j), max(hashmap[remain], j)]
    
    return []





































    

            

        