# Last updated: 12/30/2026, 9:59:38 AM
1class Solution(object):
2    def twoSum(self, numbers, target):
3        left=0
4        right=len(numbers)-1
5        while(left<right):
6            total=numbers[left]+numbers[right]
7            if total==target:
8                return(left+1,right+1)
9            elif total<target:
10                left+=1
11            else:
12                right-=1
13