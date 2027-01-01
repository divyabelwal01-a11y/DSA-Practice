class Solution(object):
    def lengthOfLongestSubstring(self, s):
        left = 0
        seen = set()
        longest_len = 0

        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left +=1

            seen.add(s[right])
            longest_len = max(longest_len,right - left +1)

        return longest_len