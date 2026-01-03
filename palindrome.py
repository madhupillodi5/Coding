class Solution:
    def isPalindrome(self, n):
        temp = n
        rev = 0

        while n > 0:
            digit = n % 10
            rev = rev * 10 + digit
            n //= 10

        return rev == temp
n=int(input()) 
sol=Solution() 
print(sol.isPalindrome(n))