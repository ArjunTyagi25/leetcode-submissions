class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        sorted_intervals = sorted(intervals)
        curr_start = sorted_intervals[0][0]
        curr_end = sorted_intervals[0][1]
        res = []

        for s, e in sorted_intervals[1:]:
            if s <= curr_end:
                curr_end = max(e, curr_end)
            else:
                res.append([curr_start, curr_end])
                curr_start = s
                curr_end = e

        res.append([curr_start, curr_end])
        return res
