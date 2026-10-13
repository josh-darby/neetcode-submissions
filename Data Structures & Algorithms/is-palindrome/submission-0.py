class Solution:
    def isPalindrome(self, s: str) -> bool:

        import re
        s = s.lower()
        s = re.sub(r'[^a-zA-Z0-9]', '', s)
        
        length = len(s)
        for i in range(len(s)):
            left = s[i]
            right = s[length-1-i]
            if left == right:
                continue
            if left != right:
                return False
        return True