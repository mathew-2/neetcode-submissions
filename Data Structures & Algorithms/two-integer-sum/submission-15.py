class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # dictt = {}

        # for i,val in enumerate(nums):
        #     if val not in dictt :
        #         dictt[val] = i
        nums2 = [(val,i) for i,val in enumerate(nums)]
        nums2 = sorted(nums2)
        l,r = 0 ,len(nums2) - 1

        while l<=r : 
            summ = nums2[l][0] + nums2[r][0]
            if summ > target:
                r -= 1
            elif summ < target:
                l +=1
            else:
                return sorted([nums2[l][1],nums2[r][1]])
        
