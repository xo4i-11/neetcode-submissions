class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        if len(nums) <=1 :
            return nums
        
        zero_count = 0 
        total_product = 1

        for num in nums:
            if num == 0:
                zero_count+=1
            else:
                total_product *= num
        
        if zero_count >= 2:
            return [0] * len(nums)

        res = []
        
        for n in nums:
            if zero_count == 1:
                if n == 0:
                    res.append(total_product)
                else:
                    res.append(0)

            elif zero_count == 0:
                added_num = int(total_product/n)
                res.append(added_num)
        
        return res

            





"""
problem:
- int array: nums

- return array output such that output[i] = product of
every elem except nums[i]

clarification:
- if empty => return []
- if len = 1 => return that num

approach:

there are 3 case that will happen:
- there is one 0 in the lst => every elem except that elem will become 0
- there is none 0 => prod of every elem/that elem
- there is >= two 0 => everything is 0

=> since there are 3 cases and they are all about the number of 0 occur in the array => we must count the number of 0 in the array first
"""