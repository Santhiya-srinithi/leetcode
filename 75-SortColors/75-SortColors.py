# Last updated: 12/28/2026, 2:45:01 PM
1class Solution(object):
2    def sortColors(self, nums):
3        zero=0
4        one=0
5        two=0
6        for i in range(len(nums)):
7            if nums[i]==0:
8                zero+=1
9            elif nums[i]==1:
10                one+=1
11            else:
12                two+=1
13        k=0
14        while(zero>0):
15            nums[k]=0
16            k+=1
17            zero-=1
18        while(one>0):
19            nums[k]=1
20            k+=1
21            one-=1
22        while(two>0):
23            nums[k]=2
24            k+=1
25            two-=1
26        for i in range(len(nums)):
27            print(nums[i]," ")
28        