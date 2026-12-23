class Solution:
    def isValid(self, s: str) -> bool:
        # return true if s is a valid string 
        # if closing before opening - invalid
        # use two pointers to check either ends
        # if they corres to each other, move forward, else return false
        # "()[]{}" "(())()"
        #       i
        # stack = 
        stack = []
        open_to_close = {"(": ")", "{": "}", "[": "]"}
        for char in s:
            if char in open_to_close:
                stack.append(char)
            else:
                if stack and open_to_close[stack[-1]] == char:
                    stack.pop()
                else:
                    return False
        return not stack


            


       


