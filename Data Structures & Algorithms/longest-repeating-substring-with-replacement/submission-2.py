class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # trying to go through the max count of a character and then just update window accordingly

        count = {}
        res = 0 
        l = 0
        maxf = 0
        for r in range(len(s)):
            count[s[r]] = 1 + count.get(s[r],0)
            maxf = max(maxf,count[s[r]])

            # here we have to see if the window is valid or not
            # > k or less
            while (r-l+1) - maxf > k:
                count[s[l]] -= 1
                l+=1
            # if window is valid do the r - l +1
            res = max(res,r - l+1)

        return res
      