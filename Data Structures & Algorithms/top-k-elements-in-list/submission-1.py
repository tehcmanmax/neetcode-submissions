class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        if not nums:
            return []

        dict_num = {}

        for num in nums:
            dict_num[num] = dict_num.get(num, 1) + 1
        
        sorted_dict = {}
        sorted_dict = dict(sorted(dict_num.items(), key = lambda item:  item[1])) #n log n

        result = []
        for key, val in reversed(sorted_dict.items()):
            if len(result) < k:
                result.append(key)

        return result