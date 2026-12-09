class Solution:
    def validPalindrome(self, s: str) -> bool:
        def checkPalindrome(i, j, isDeleted):
            if j < i:
                return True

            if s[i] == s[j]:
                return checkPalindrome(i+1, j-1, isDeleted)
            else:
                if isDeleted:
                    return False
                else:
                    return checkPalindrome(i+1, j, True) or checkPalindrome(i, j-1, True)

        return checkPalindrome(0, len(s)-1, False)
