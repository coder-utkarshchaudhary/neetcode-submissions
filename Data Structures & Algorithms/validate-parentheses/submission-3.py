class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for i in range(len(s)):
            if s[i] in ["(", "[", "{"]:
                stack.append(s[i])
            else:
                if not stack:
                    return False
                if s[i] == "]" and stack[-1] == "[":
                    stack.pop(-1)
                elif s[i]==")" and stack[-1]=="(":
                    stack.pop(-1)
                elif s[i]=="}" and stack[-1]=="{":
                    stack.pop(-1)
                else:
                    return False

        return len(stack)==0