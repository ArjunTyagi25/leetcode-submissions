class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        sorted_intervals = sorted(intervals, key=lambda x: x[1])
        res = 0
        curr_end = sorted_intervals[0][1]

        for s, e in sorted_intervals[1:]:
            if s < curr_end:
                curr_end = min(e, curr_end)
                res += 1
            else:
                curr_end = e

        return res
