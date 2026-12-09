class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l,r = 0, len(nums)-1
        if l>r:
            return -1

        while l <= r:
            m = (l+r)//2
            if target > nums[m]:
                l=m+1
            elif target < nums[m]:
                r=m-1
            else:
                return m
        return -1
            
        
        #Olog(n) to binary search distinct
        #use two pointer l, r
        #midpoint m =l+r//2
        #if target > nums[m] move l = m+1
        #leif target < nums[m] move r = m-1
        #if target=nums[m] return m
       
        