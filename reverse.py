class Solution:
    def reverseNumber(self, n):
        return int(str(n)[::-1])
n=int(input())
sol=Solution()
print(sol.reverseNumber(n))