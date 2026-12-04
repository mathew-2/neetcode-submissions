class Solution:
    def findMin(self, nums: List[int]) -> int:
        # first try to find the beginning of the sorting

        l , r = 0 , len(nums) - 1

        res = nums[l]

        while (l <= r):
            m = (l + r)//2
            if nums[l] < nums[r]:
                res = min(res,nums[l])
                break
            
            # left sorted
            res= min(res,nums[m])
            if nums[m] >= nums[l]:
                l = m +1
            # right sorted
            else:
                r = m -1
        
        return res



        