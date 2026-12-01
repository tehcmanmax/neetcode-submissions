from collections import Counter #python idomatic

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        if not nums:
            return []

        counts = Counter(nums) # avoids manually filling the dictionary

        for num in nums:
            counts[num] = counts.get(num, 0) + 1

        most_freq = max(counts.values())
        freq_bucket = [[] for _ in range(most_freq + 1)]

        for num, frequency in counts.items():
            freq_bucket[frequency].append(num)

        result = []
        for bucket in reversed(freq_bucket):
            for num in bucket:
                result.append(num)
                if len(result) >= k:
                    return result

        return result