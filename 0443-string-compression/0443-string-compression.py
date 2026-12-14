class Solution:
    def compress(self, chars: list[str]) -> int:
        a = []
        count = 1

        for i in range(1, len(chars)):
            if chars[i] == chars[i-1]:
                count += 1
            else:
                a.append(chars[i-1])

                if count > 1:
                    a.extend(str(count))

                count = 1

        if len(chars) > 0:
            a.append(chars[-1])

            if count > 1:
                a.extend(str(count))

        chars[:] = a
        return len(a)