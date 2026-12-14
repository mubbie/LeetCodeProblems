from typing import List


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        products = [1] * len(nums)
        prefix = suffix = 1
        for i, value in enumerate(nums):
            products[i] = prefix
            prefix *= value
        for i in reversed(range(len(nums))):
            products[i] *= suffix
            suffix *= nums[i]
        return products
