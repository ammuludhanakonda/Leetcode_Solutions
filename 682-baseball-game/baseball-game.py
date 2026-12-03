class Solution:
    def calPoints(self, operations: list[str]) -> int:
        s = []
        n = len(operations)
        for i in range(n):
            if operations[i] != 'C' and operations[i] != 'D' and operations[i] != '+':
                s.append(int(operations[i]))
            if operations[i] == 'C':
                s.pop()
            if operations[i] == 'D':
                x = int(s[-1])
                s.append(x*2)
            if operations[i] == '+':
                x = int(s[-1])
                y = int(s[-2])
                s.append(x+y)
        tot_sum = sum(s)
        return tot_sum