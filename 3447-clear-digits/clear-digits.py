class Solution:
    def clearDigits(self, s: str) -> str:
        t = []
        for ch in s:
            t.append(ch)
            if t and t[-1].isalpha and ch.isdigit():
                t.pop()
                t.pop()
        return "".join(t)