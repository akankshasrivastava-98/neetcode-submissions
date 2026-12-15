class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        mostFrequent = 0
        charDict = {}
        l,r = 0,0
        maxLen = 0
        while r<len(s):
            charDict[s[r]] = charDict.get(s[r],0)+1
            mostFrequent = max(mostFrequent,charDict[s[r]])
            change = (r-l+1)-mostFrequent 
            while change>k:
                charDict[s[l]] -=1
                l +=1
                change = (r-l+1)-mostFrequent 
            maxLen = max(r-l+1, maxLen)
            r+=1
        return maxLen
            

        