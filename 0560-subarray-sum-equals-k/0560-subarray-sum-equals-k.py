class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count={0:1}
        s=0
        ans=0
        for i in nums:
            s+=i
            if s-k in count:
                ans+=count[s-k]
            if s in count:
                count[s]+=1
            else:
                count[s]=1
        return ans
        