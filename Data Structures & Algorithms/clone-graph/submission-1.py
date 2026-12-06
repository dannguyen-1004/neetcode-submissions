"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def helper(self, node, visited):
        visited = visited
        if node is None:
            return None

        rootNode = Node(node.val)

        if node not in visited:
            visited[node] = rootNode
        else:
            return visited[node]

        for neighbor in node.neighbors:
            cloneNeighbors = self.helper(neighbor, visited)
            rootNode.neighbors.append(cloneNeighbors)
            
        
        return rootNode

    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        return self.helper(node, {})
    
