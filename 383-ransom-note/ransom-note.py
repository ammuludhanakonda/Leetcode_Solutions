class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        freq1 = {}
        freq2 = {}
        for ch in ransomNote:
            freq1[ch] = freq1.get(ch , 0)+1
        for ch in magazine:
             freq2[ch] = freq2.get(ch , 0)+1

        for ch in freq1:
            if freq2.get(ch , 0) < freq1[ch]:
                return False
        return True      
        