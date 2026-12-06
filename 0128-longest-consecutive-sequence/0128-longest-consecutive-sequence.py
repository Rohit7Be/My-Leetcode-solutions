class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        maxC = 0
        setN = set(nums)

        for i in setN:
            if i-1 not in setN:
                c = 1
                num = i

                while num+1 in setN:
                    num+=1
                    c+=1
                maxC = max(maxC,c)
        
        return maxC