class Solution:
    def minOperations(self, logs: list[str]) -> int:
        stack = []
        for x in logs:
            if x == "../":
                if  stack:
                    stack.pop()
            elif x == './':
                continue
            else:
                stack.append(x)
        return len(stack)