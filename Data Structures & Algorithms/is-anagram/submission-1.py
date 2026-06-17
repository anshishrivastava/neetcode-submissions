class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False

        charSet = dict()
        for char in s:
            if char not in charSet:
                charSet[char] = 1
            else:
                charSet[char] += 1
        
        for char in t:
            if char not in charSet:
                return False
            else:
                charSet[char] -= 1

        for v in charSet.values():
            if v > 0:
                return False
        
        return True