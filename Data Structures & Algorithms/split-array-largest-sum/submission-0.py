class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        l, r = max(nums), sum(nums)
        res = r

        while l <= r:
            cap = (l + r) // 2

            sub = 1
            curr_sum = 0

            for num in nums:
                if curr_sum + num > cap:
                    sub += 1
                    curr_sum = num
                
                else:
                    curr_sum += num
            

            if sub <= k:
                res = cap
                r = cap - 1
            
            else:
                l = cap + 1
        

        return res
        