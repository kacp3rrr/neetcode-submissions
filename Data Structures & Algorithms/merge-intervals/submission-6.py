class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: (x[0], x[1]))
        res = []
        currStart, currEnd = intervals[0][0], intervals[0][1]
        for i in range(1, len(intervals)):
            if intervals[i][0] <= currEnd:
                currEnd = max(intervals[i][1], currEnd)
            else:
                res.append([currStart, currEnd])
                currStart, currEnd = intervals[i][0], intervals[i][1]
        res.append([currStart, currEnd])
        return res