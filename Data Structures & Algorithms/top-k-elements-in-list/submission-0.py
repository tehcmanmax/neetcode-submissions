class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        if not nums:
            return []

        dict_num = {}
        for num in nums:
            dict_num[num] = dict_num.get(num, 0) + 1

        most_freq = max(dict_num.values())
        freq_bucket = [[] for _ in range(most_freq + 1)]

        for num, frequency in dict_num.items():
            freq_bucket[frequency].append(num)

        result = []
        for bucket in reversed(freq_bucket):
            for num in bucket:
                result.append(num)
                if len(result) >= k:
                    return result

        return result