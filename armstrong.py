class Solution:
    def isArmstrong(self, n):
        temp = n
        digits = len(str(n))
        total = 0

        while n > 0:
            digit = n % 10
            total += digit ** digits
            n //= 10

        return total == temp
n=int(input())
sol=Solution()
print(sol.isArmstrong(n))