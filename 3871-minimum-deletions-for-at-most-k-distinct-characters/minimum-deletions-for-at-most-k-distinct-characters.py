class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count = {}
        a = []

        for i in s:
            if i in count:
                count[i] += 1
            else:
                count[i] = 1

        if len(count) <= k:
            return 0

        for key, value in count.items():
            a.append(value)

        m = sorted(a)

        return sum(m[:len(count)-k])