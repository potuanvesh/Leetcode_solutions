class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        p=len(nums)/2
        count={}
        for i in nums:
            if i in count:
                count[i]+=1
            else:
                count[i]=1
        for key,value in count.items():
            if value>p:
                return key
        