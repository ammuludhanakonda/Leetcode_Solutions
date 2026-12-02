class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        cnt = 0
        s = set(allowed)
        for word in words:
            flag = True
            for ch in word:
                if ch not in s:
                    flag = False
                    break
            if flag:
                cnt += 1
        return cnt