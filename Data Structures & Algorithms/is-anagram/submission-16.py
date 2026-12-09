class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_dic = {}
        t_dic = {}

        for char in s:
           s_dic[char] = s_dic.get(char,0) + 1

        for char in t:
            t_dic[char] = t_dic.get(char,0) + 1

        #now check
        for key in s_dic:
            if s_dic[key] != t_dic.get(key,0):
                return False
        return True


        #anagram same freqn, same length
        #invalid if not same len then return False
        #if same length then check + store freq of each char
        #the check if each char have same freq if not false, if true then return True

       