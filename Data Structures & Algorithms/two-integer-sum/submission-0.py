class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        resl=[]
        seen=set()
        for i in range(len(nums)):
            if target-nums[i] in seen:
                resl.append(nums.index(target-nums[i]))
                resl.append(i)
            else:
                seen.add(nums[i])
        return resl