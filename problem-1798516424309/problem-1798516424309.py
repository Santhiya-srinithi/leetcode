# Last updated: 12/29/2026, 9:23:44 AM
1class Solution(object):
2    def isPowerOfTwo(self, n):
3        if(n<=0):
4            return False
5        while(n%2==0):
6            n=n//2
7        return n==1