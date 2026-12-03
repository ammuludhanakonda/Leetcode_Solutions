class Solution:
    def makeGood(self, s: str) -> str:
        t = []
        for ch in s:
            if t and ch != t[-1] and ch.lower() == t[-1].lower():
                t.pop()
            else:
                t.append(ch)

        res = "".join(t)
        return res
                