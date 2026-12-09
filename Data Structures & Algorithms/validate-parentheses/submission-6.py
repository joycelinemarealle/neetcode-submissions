class Solution:
    def isValid(self, s: str) -> bool:

        stack = []
        closeToOpen = {'}': '{', ']' : '[', ')' : '('}

        for c in s:
            #if closing bracket popp
            if c in closeToOpen:
                #check if a match with top of stack
             
             if stack and closeToOpen[c] == stack[-1]:
                stack.pop()
             else:
                return False
             #if open brack add to stack
            else:
                stack.append(c)
        #if stack empty
        if not stack:
            return True 
        else:
            return False

        #dictionaries }:{
        #loop through s
            #check if bracket is closing bracket if it is then check if previous complement opening
            #check if top value in stack is value of closing bracket. if yes pop off stack then check next in s and top of stack
            #if not then return False
        #if open brack add to stack
        #if stack empty then popped off evertyhing return True else False since if not empty means that brackets not a match

        