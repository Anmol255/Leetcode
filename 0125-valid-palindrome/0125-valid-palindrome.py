class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        left,right=0,len(s)-1
        arr=[]

        while left<right:
            while left < right and not s[left].isalnum():
                left+=1

            while right>left and not s[right].isalnum():
                right-=1
            if s[left].lower()!=s[right].lower():
                return False

            left+=1
            right-=1
        return True
    
    
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna