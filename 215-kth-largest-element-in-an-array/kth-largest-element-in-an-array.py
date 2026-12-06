class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        sizeK_heap = []
        heapq.heapify(sizeK_heap)

        for num in nums:
            heapq.heappush(sizeK_heap, num)

            if len(sizeK_heap) > k:
                heapq.heappop(sizeK_heap)

        return sizeK_heap[0]