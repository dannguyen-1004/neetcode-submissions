from collections import deque
class Solution:

    
    def orangesRotting(self, grid: List[List[int]]) -> int:
        queue = deque() #[row, col, min]
        totalminute = 0
        for i in range(len(grid)):
            for x in range(len(grid[i])):
                if grid[i][x] == 2:
                    queue.append([i, x, 0])

        
        while len(queue) > 0:
                            currnode = queue.popleft()
                            totalminute = max(totalminute, currnode[2])
                            if currnode[0] > 0 and grid[currnode[0]-1][currnode[1]] == 1:
                                queue.append([currnode[0]-1, currnode[1],currnode[2] + 1])
                                grid[currnode[0]-1][currnode[1]] = 3
                            
                            if currnode[0] < len(grid) - 1 and grid[currnode[0]+1][currnode[1]] == 1:
                                queue.append([currnode[0]+1, currnode[1],currnode[2] + 1])
                                grid[currnode[0]+1][currnode[1]] = 3


                            if currnode[1] > 0 and grid[currnode[0]][currnode[1] - 1] == 1:
                                queue.append([currnode[0], currnode[1] - 1,currnode[2] + 1])
                                grid[currnode[0]][currnode[1] - 1] = 3
                            
                            if currnode[1] < len(grid[i]) - 1 and grid[currnode[0]][currnode[1] + 1] == 1:
                                queue.append([currnode[0], currnode[1] + 1,currnode[2] + 1])
                                grid[currnode[0]][currnode[1] + 1] = 3

        for i in range(len(grid)):
            for x in range(len(grid[i])):
                if grid[i][x] == 1:
                    return -1
        
        return totalminute
