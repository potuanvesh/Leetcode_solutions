class Solution(object):
    def isPalindrome(self, s):
        superi=""
        for i in s:
            if i.isalnum():
                superi=superi+i.lower()
      
        rev=superi[::-1]
        return superi==rev