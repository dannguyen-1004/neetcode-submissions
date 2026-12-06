class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        res[-1] = 0
        for i in range(len(temperatures) - 2, -1, -1):
            if temperatures[i] < temperatures[i + 1]:
                res[i] = 1
            else:
                totaljumps = 1
                j = 1
                while j > 0:
                    if temperatures[i + j] <= temperatures[i]:
                        if res[i + j] == 0:
                            break

                        j += res[i + j]
                    else:
                        res[i] = j
                        break
                    


        return res


        #time complexity On, space is On
        