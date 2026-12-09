class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        freq = {}
        for char in s:
            freq[char] = freq.get(char, 0) + 1
        for char in t:
            freq[char] = freq.get(char, 0) - 1
        
        is_valid = all(count == 0 for count in freq.values())
        return is_valid