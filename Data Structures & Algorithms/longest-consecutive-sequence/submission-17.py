class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        
        numSet = set(nums)
        longest = 0

        for num in numSet:
            # only start with the first letter of the sequences
            if num-1 not in numSet:
                length = 0 

                #start from the first elem, then count the whole sequences
                while num + length in numSet:
                    length +=1
                
                longest = max(length, longest)
        
        return longest
                    

        




 ##IDEAS:
        # check the left neighbor of every value in the list to figure out if it is a start of a sequence or not
        #for ex:
        # [100,4,200,1,3,2]
        # 100->
        # 200->
        # 1->2->3->4->
            
            







def longest(nums):
    if len(nums) == 0:
        return 0
    
    nums = set(nums)
    count = 0

    for num in nums:
        if num -1 not in nums:
            track = 0

            while num + track in nums:
                track +=1
            
            count =  max(count, track)

    return count




"""
problem:
    - array of int: nums
    - return: length of largest consecutive sequence of elem


clarification:
    - empty => return 0
    - same length => return 1 of them
    - 1 elem => return 1
    - duplicate elem => ignore the dup (we can use a set for it)


idea:
- first, use set to ignore the duplication
- since we need to track the longest sequence => create a var called max_length (=0) to track
- next, we check to the left of each elem to see if its the first elem of the sequence or not:
    + if not (elem-1 in the set) => skip
    + if it is (elem-1 not in the set) => start counting 

run time: O(n)
space: O(n) due to the set
"""


def longest_consecutive_sequence(nums):
    unique_nums = set(nums)

    if len(unique_nums) <=1:
        return len(unique_nums)
    
    max_length = 0

    for num in unique_nums:
        if num-1 in unique_nums:
            continue
        else:
            count = 1
            while num + count in unique_nums:
                count +=1

            max_length = max(max_length, count)


    return max_length 

    






































        