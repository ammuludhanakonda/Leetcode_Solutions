class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        x = [1]
        y = [1 , 1]
        res = []
        res.append(x)
        res.append(y)
        a = []
        a.append(x)
        b = []
        b.append(x)
        b.append(y)
        if numRows == 1:
            return a
        if numRows == 2:
            return b
        for i in range(2 , numRows):
            l = []
            l.append(1)
            r = res[i-1]
            for j in range(len(r)-1):
                l.append(r[j] + r[j+1])
            l.insert(i , 1)
            res.append(l)
        return res