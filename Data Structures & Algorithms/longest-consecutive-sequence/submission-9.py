class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        unique = set(nums)

        count, max_count = 1, 1

        for num in unique:
            index = num
            if num - 1 not in unique: # avoid predecessor
                while index + 1 in unique:
                    count += 1
                    max_count = max(count, max_count)
                    index += 1
                count = 1

        return max_count
