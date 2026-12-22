class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ans = []
        pre= [1]
        pos = [1]
        for i in range (len(nums)):
            pre.append (pre[i] * nums[i])
            pos.append(pos[i]* nums[len(nums) -1 - i])
        pos = pos[::-1]
        for i in range(len(nums)):
            ans.append(pre[i] * pos [i+1])
        return ans

         