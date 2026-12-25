class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for num in nums:
            if num in seen:
                return True
            else:
                seen.add(num)

        return False






"""
idea: 
-  we want to check dup => the best approach is set since
to get an elem in set cost O(1) time

time: 0(N)
space: O(N)


"""


def contain_dup(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return True
        else:
            seen.add(num)

    return False
