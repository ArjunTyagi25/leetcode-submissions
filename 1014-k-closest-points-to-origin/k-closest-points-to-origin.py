class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        dist = []

        for x, y in points:
            d = pow(x,2) + pow(y,2)
            dist.append([d, [x, y]])

        heapq.heapify(dist)
        res = []

        for _ in range(k):
            res.append(heapq.heappop(dist)[1])

        return res