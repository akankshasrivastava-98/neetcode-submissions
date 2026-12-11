class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charDict = {}
        l,r = 0,0
        n = len(s)
        maxLen = 0
        while r<n:
            charDict[s[r]] = charDict.get(s[r],0)+1
            while charDict[s[r]]>1:  
                charDict[s[l]] -=1
                if charDict[s[l]] == 0:
                    del charDict[s[l]]
                l += 1
            maxLen = max(maxLen,r-l+1)
            r +=1
        return maxLen
        