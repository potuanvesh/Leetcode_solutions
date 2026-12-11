class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        res=s.split()
        a=res[:k]
        return " ".join(a)
        