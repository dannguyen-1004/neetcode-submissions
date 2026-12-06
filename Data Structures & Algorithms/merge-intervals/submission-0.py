class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        countf = {} #num -> [#ofstart, #ofend]
        state = 0
        res = []

        #build dict
        for interval in intervals:

            if interval[0] not in countf:
                countf[interval[0]] = [0, 0]

            countf[interval[0]][0] += 1

            if interval[1] not in countf:
                countf[interval[1]] = [0, 0]
            
            countf[interval[1]][1] += 1

        start = None
        for i in range(1001):
            if i in countf:
                if state == 0 and countf[i][0] > 0:
                    start = i

                state += countf[i][0]
                state -= countf[i][1]
                
                if state == 0:
                    res.append([start, i])
        
        return res