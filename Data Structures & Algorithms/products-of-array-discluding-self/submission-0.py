class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        productPrefix = [0] * len(nums)
        productPrefixRev = [0] * len(nums)
        productPrefixExcl = [0] * len(nums)

        productPrefix[0] = nums[0]
        productPrefixRev[-1] = nums[-1]
        for i in range(1, len(nums)):
            productPrefix[i] = nums[i] * productPrefix[i - 1]

        for i in reversed(range(len(nums) - 1)):
            productPrefixRev[i] = nums[i] * productPrefixRev[i + 1]

        productPrefixExcl[0] = productPrefixRev[1]
        for i in range(1, len(nums) - 1):
            productPrefixExcl[i] = productPrefix[i - 1] * productPrefixRev[i + 1]

        productPrefixExcl[-1] = productPrefix[-2]

        return productPrefixExcl
