class Solution:
    def replaceDigits(self, s: str) -> str:
        p=""
        l=""
        for i in s:
            if i.isalpha():
                p+=i
                l=i
            elif i.isdigit():
                p+=chr(ord(l)+int(i))
        return p
