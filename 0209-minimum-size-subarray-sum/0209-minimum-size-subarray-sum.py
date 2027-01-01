class Solution(object):
    def minSubArrayLen(self, target, nums):
        left = 0
        window_sum = 0
        min_length = float('inf')

        for right in range(len(nums)):
            window_sum += nums[right]

            while window_sum >=target:

                length = right - left +1
                min_length = min(min_length , length)
                window_sum -= nums[left]
                left +=1
                
        return 0 if min_length == float('inf') else min_length

       


        