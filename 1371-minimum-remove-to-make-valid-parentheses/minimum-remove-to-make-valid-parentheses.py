class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        stack = []
        res = [-1] * len(s)

        for i in range(len(s)):
            if s[i] != "(" and s[i] != ")":
                res[i] = s[i]
            else:
                if s[i] == "(":
                    stack.append(i)
                    res[i] = s[i]
                else:
                    if len(stack) > 0:
                        stack.pop()
                        res[i] = s[i]
        
        for i in stack:
            res[i] = -1

        res_str = ""
        for i in range(len(res)):
            if res[i] != -1:
                res_str += res[i]

        return res_str
