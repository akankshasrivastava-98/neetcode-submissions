class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)
        if n > m:
            return False

        need = [0] * 26
        window = [0] * 26
        for c in s1:
            need[ord(c) - ord('a')] += 1

        for r in range(m):
            window[ord(s2[r]) - ord('a')] += 1          # add the new char on the right
            if r >= n:
                window[ord(s2[r - n]) - ord('a')] -= 1  # remove the char that slid out
            if window == need:
                return True
        return False
        
        