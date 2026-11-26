class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()

        if not nums:
            return 0

        count = 1
        max_count = 1

        for i in range(len(nums) - 1):
            if nums[i] == nums[i + 1]:
                continue
            elif nums[i] + 1 == nums[i + 1]:
                count += 1
                if count > max_count:
                    max_count = count
            else:
                count = 1

        return max_count
