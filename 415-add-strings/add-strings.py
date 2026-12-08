class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        i, j = len(num1)-1, len(num2)-1
        res = ""
        carry = 0

        while i >= 0 and j >= 0:
            digit = int(num1[i]) + int(num2[j]) + carry
            res = str(digit%10) + res
            if digit >= 10:
                carry = 1
            else:
                carry = 0

            i -= 1
            j -= 1

        while i < 0 and j >= 0:
            digit = int(num2[j]) + carry
            res = str(digit%10) + res
            if digit >= 10:
                carry = 1
            else:
                carry = 0

            j -= 1

        while j < 0 and i >= 0:
            digit = int(num1[i]) + carry
            res = str(digit%10) + res
            if digit >= 10:
                carry = 1
            else:
                carry = 0

            i -= 1

        if carry == 1:
            res = str(carry) + res
        return res
