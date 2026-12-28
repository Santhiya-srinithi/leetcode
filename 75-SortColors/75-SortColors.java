// Last updated: 12/28/2026, 2:36:07 PM
1class Solution {
2    public void sortColors(int[] nums) {
3        int zero=0;
4        int one=0;
5        int two=0;
6        for(int i=0;i<nums.length;i++){
7            if(nums[i]==0){
8                zero++;
9            }
10            else if(nums[i]==1){
11                one++;
12            }
13            else{
14                two++;
15            }
16        }
17        int k=0;
18        while(zero>0){
19            nums[k]=0;
20            k++;
21            zero--;
22        }
23        while(one>0){
24            nums[k]=1;
25            k++;
26            one--;
27        }
28        while(two>0){
29            nums[k]=2;
30            k++;
31            two--;
32        }
33        for(int i=0;i<nums.length;i++){
34            System.out.println(nums[i]+" ");
35        }
36        
37    }
38}