class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = {}

        for num in nums:
            freq[num] = 1 + freq.get(num, 0)

        count = []
        for num, c in freq.items():
            count.append((-c, num))

        heapq.heapify(count)
        res = []

        for i in range(k):
            res.append(count[0][1])
            heapq.heappop(count)

        return res