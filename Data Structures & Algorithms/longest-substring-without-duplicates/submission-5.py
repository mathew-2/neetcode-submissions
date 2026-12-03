class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # put characters in a hashmap and increase decrease window until max is found
        # l and r are to find length
        l = 0
        sett = set()
        maxlen = 0 
        for r in range(len(s)):
            while s[r] in sett:
                sett.remove(s[l])
                l+=1

            sett.add(s[r])
            maxlen = max(maxlen,r-l+1)

        return maxlen
            

