class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        seen = {} #key value complement, index

        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            #add num and indice
            seen[num] = i


        #set called seen to store the complement
        #loop through array enumarate to have indices
        #check if not add num and indice to map,f complement in set, if yes return indices,
        #time BigO(n) looping, spacebig O(1)
        