class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        res = [0]*len(nums)
        posI = 0
        negI = 1

        for i in range(len(nums)):
            if nums[i]>=0:
                res[posI] = nums[i]
                posI +=2
            else:
                res[negI] = nums[i]
                negI +=2

        return res