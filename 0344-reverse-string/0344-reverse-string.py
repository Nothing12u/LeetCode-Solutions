class Solution:
    def reverseString(self, s: List[str]) -> None:
        p=0
        l=len(s)-1
        while l>p:
            s[p],s[l]=s[l],s[p]
            p+=1
            l-=1
        return s