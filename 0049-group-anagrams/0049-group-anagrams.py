class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        p=[]
        d={}
        for i in strs:
            k="".join(sorted(i))
            if k not in d:
                d[k]=[]
            d[k].append(i)
        return list(d.values())
            