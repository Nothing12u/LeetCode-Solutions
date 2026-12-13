class Solution:
    def reverseWords(self, s: str) -> str:
        a=""
        p=s.split()[::-1]
        for i in range(len(p)):
            if i==len(p)-1:
                a+=p[i]
            else:
                a+=p[i]+" "
        return a