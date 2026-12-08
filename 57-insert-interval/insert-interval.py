class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        unmerged_intervals = []
        inserted = False

        for interval in intervals:
            if interval[0] < newInterval[0]:
                unmerged_intervals.append(interval)
            else:
                if not inserted:
                    unmerged_intervals.append(newInterval)
                    inserted = True
                unmerged_intervals.append(interval)

        if not inserted:
            unmerged_intervals.append(newInterval)
        if intervals == []:
            return [newInterval]

        res = []
        curr_start, curr_end = unmerged_intervals[0][0], unmerged_intervals[0][1]

        for s, e in unmerged_intervals[1:]:
            if s <= curr_end:
                curr_end = max(curr_end, e)
            else:
                res.append([curr_start, curr_end])
                curr_start = s
                curr_end = e

        res.append([curr_start, curr_end])
        return res