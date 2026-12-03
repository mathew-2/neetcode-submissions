class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # put characters in a hashmap and increase decrease window until max is found
        # l and r are to find length
        l = 0
        dictt = {}
        maxlen = 0 
        for r in range(len(s)):
            while s[r] in dictt:
                dictt[s[l]] -=1
                if dictt[s[l]] == 0:
                    dictt.pop(s[l],None)
                l+=1

            dictt[s[r]] =1
            maxlen = max(maxlen,r-l+1)

        return maxlen
            

