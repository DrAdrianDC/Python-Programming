class Solution:
    def isPalindrome(self, x: int) -> bool:
        # Negative numbers cannot be palindromes
        if x < 0:
            return False 

        # Number of digits
        n = len(str(x))

        left = 0
        right = n - 1

        while left < right:

            # Extract left digit
            left_digit = (x // (10 ** (n - 1 - left))) % 10

            # Extract right digit
            right_digit = (x // (10 ** (n - 1 - right))) % 10

            # Compare digits
            if left_digit != right_digit:
                return False

            left += 1
            right -= 1

        return True     