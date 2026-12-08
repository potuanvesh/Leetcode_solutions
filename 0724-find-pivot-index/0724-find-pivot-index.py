class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        a=[]
        b=[]
        sumi=0
        for i in nums:
            sumi+=i
            a.append(sumi)
        ep=0
        for i in nums[::-1]:
            ep+=i
            b.insert(0,ep)
        for i in range(len(nums)):
            if a[i]==b[i]:
                return i
        return -1

        