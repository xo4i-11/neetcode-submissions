class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # edge case: number of elem < k number
        if len(nums) < k:
            return []
        
        #find the num of occurance of each elem
        hashmap = {}
        for num in nums:
            if num in hashmap:
                hashmap[num] +=1
            else:
                hashmap[num] = 1
        
        #create buckets
        buckets = []
        for i in range(len(nums)+1):
            buckets.append([])

        # store elem in each bucket
        for key, val in hashmap.items():
            buckets[val].append(key)
        
        res = []

        # loop backward
        for j in range(len(buckets)-1, -1, -1):
            lst = buckets[j]

            for elem in lst:
                res.append(elem)
                k -=1
                if k == 0:
                    return res

        return res
                
                





"""
idea:
- array: nums
- int: k

- return k most frequent elem within the array


clarify:
- if the nums empty or len(nums) < k => return []
- if there are 2 elem that have the same count => return 1 of them


approach:
- we can use bucket sort
- we gonna crete a list called buckets such that: 
    + idx = num of occurance of the elem
    + each bucket will be represented as a list that store elem that has the correspond number of occurance
    + for example: [1,2,2,3,3,3,3,4,4]
             => [[], [1], [2,4], [3]]
                  0   1     2     3   

- after got all the bucket, we loop reversely k time and find the k most frequent num

"""
        