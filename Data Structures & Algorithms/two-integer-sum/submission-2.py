class Solution(object):
    def twoSum(self, nums, target):
       dict={}
       for i in range(len(nums)):
            rem=target-nums[i]
            if rem in dict:
                return [dict[rem],i]
            dict[nums[i]]=i    