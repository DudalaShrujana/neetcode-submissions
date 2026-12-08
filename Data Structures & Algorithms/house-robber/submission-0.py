class Solution:
    def rob(self, nums: List[int]) -> int:
        rob1 = 0
        rob2 = 0

        for num in reversed(nums):
            new_rob = max(num + rob2, rob1)
            rob2 = rob1
            rob1 = new_rob
        
        return rob1