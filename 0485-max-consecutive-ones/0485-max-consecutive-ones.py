class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        cnt=0
        max=0
        for i in (nums):
            if i==1:
                cnt+=1
            if cnt>=max:
                max=cnt
            if (i==0):
                cnt=0
        return max
                