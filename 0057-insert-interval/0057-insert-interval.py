class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        res=[]
        i=0

        while i<len(intervals) and intervals[i][1]<newInterval[0]:
            res.append(intervals[i])
            i+=1

        while i<len(intervals) and intervals[i][0] <=newInterval[1]:
            newInterval[i][0]=min(intervals[i][0],newInterval[0])
            newInterval[i][1]=min(intervals[i][1],newInterval[1])
            i+=1
        res.append(newInterval)
        
        while i<len(intervals):
            res.append(intervals[i])
            i+=1
    

        return res