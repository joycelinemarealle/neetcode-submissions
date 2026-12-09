class Solution:
    def isPalindrome(self, s: str) -> bool:

        str = ''
        for char in s:
           if char.isalnum():
            str += char.lower()
        
        return str == str[::-1]
        #string reads same forward and backwards
        #remove space and only have same letter case
        #have empty str ""
        #loop str then make lower case and only take alphanumeric and add it to str
        #then compae str with its reverse  if not same then False
        #return True
        