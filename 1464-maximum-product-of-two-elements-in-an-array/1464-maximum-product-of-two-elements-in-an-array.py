class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        cnt=0
        for i in range(len(nums)):
           for j in range (i+1,len(nums)):
              product=(nums[i]-1)*(nums[j]-1)
              if product>cnt:
                cnt=product
        return cnt
         

