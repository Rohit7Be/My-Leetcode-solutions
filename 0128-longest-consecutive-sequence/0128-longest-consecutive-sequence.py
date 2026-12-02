class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        maxC = 0
        setN = set(nums)
        for i in setN:
            if i-1 not in setN:
                num = i                 
                c = 1
            
                while num+1 in setN:
                    c+=1
                    num+=1

                maxC = max(maxC,c)
        return maxC