#brute force method (178ms)
class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        target=list()
        for i in range (0,len(nums)):
            sta=nums[i]
            s=0
            for j in range (0,len(nums)):
                if nums[j] < sta:
                    s+=1
            target.append(s)
        return target   


#optimized method (120ms)
class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        target=list()
        for i in nums:
            s=0
            for j in nums:
                if j < i:
                    s+=1
            target.append(s)
        return target   