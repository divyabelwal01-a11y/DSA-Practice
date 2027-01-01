class Solution(object):
    def findMaxAverage(self, nums, k):
        window_sum = float(sum(nums[:k]))
        max_avg = window_sum
        

        for i in range(k,len(nums)):
            window_sum = window_sum + nums[i]-nums[i-k]
            max_avg = max(max_avg,window_sum)

        return max_avg/k