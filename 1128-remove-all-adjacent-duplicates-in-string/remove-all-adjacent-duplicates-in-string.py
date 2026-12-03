class Solution:
    def removeDuplicates(self, s: str) -> str:
        t = []
        for ch in s:
            if t and ch == t[-1]:
                t.pop()
            else:
                t.append(ch)
        return "".join(t)