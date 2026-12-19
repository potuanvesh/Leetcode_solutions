class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        p=[]
        a=""
        for i in words:
            a+=i
            p.append(a)
        for i in p:
            if i==s:
                return True
        return False
        