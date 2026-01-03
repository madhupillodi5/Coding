class Solution:
    def findDivisors(self, n):
        divisors = []
        for i in range(1, n + 1):  # Check all numbers from 1 to n
            if n % i == 0:         # If i divides n completely
                divisors.append(i)
        return divisors
sol = Solution()
print(sol.findDivisors(12))