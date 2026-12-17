class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:


        if ch not in word:
            return word
        else:

            a=[]
            for i in range(len(word)):
                if word[i] in ch:
                    b= i
                    break
            p=word[0:b+1][::-1]
            a[:]=p[::]
            for j in range(b+1,len(word)):
                a.append(word[j])
        return "".join(a)


                