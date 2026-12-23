class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(t) != len(s):
            return False

        seen = {}
        for i in range(len(s)):
            if s[i] in seen:
                seen[s[i]] += 1
            else:
                seen[s[i]] = 1


        for j in range(len(t)):
            if t[j] not in seen or seen[t[j]] == 0:
                return False
            seen[t[j]] -= 1
        return True
            
            