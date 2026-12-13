class Solution:
    def isValid(self, s: str) -> bool:
        closeToOpen = {"}": "{", "]": "[", ")":"("}
        stack = [] #track open brackets

        for b in s:
            #if close bracket
            if b in closeToOpen:
                if stack and closeToOpen[b] == stack[-1]:
                    stack.pop()
                else:
                    return False

            #if open bracket
            else: stack.append(b)

        #check if stack empty
        if not stack:
            return True
        else:
            return False #brackets still remainig

        #if empty -> return False
        #do we have situation where no matching? return False
        #must have atleast one/
        #hashmpa key:val }:{ and stack
        #loop through strings
            #if close:
                #check if stack not empty and the top at stack == this char
                #if not return False
            #else: open add to stack