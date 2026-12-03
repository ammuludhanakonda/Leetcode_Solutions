class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        x = []
        y = []
        for i in range(len(s)):
            if s[i] != '#':
                x.append(s[i])
            if s[i] == '#' and x:
                x.pop()
        for i in range(len(t)):
            if t[i] != '#':
                y.append(t[i])
            if t[i] == '#' and y:
                y.pop()
        if x == y:
            return True
        else:
            return False