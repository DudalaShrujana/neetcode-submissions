class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        dead = set(deadends)
        
        # If the starting state or target is a deadend, return -1
        if "0000" in dead or target in dead:
            return -1
        if target == "0000":
            return 0
            
        queue = deque([("0000", 0)]) # (current_state, turns)
        visited = set(["0000"]) | dead
        
        while queue:
            current_state, turns = queue.popleft()
            
            if current_state == target:
                return turns
                
            # Generate all 8 possible next states
            for i in range(4):
                digit = int(current_state[i])
                
                for move in (-1, 1):
                    new_digit = (digit + move) % 10
                    next_state = current_state[:i] + str(new_digit) + current_state[i+1:]
                    
                    if next_state not in visited:
                        visited.add(next_state)
                        queue.append((next_state, turns + 1))
                        
        return -1

        