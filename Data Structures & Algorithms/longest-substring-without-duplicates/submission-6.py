class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        arr = set()
        val = 0
        l= 0
        for r in range(len(s)):
            while s[r] in arr:
                arr.remove(s[l])
                l+=1
            arr.add(s[r])
            val = max(val,r-l+1)

        return val


