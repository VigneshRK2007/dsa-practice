class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        
        check = set()

        for i in nums:
            if i not in check:
                check.add(i)
            else: 
                return True
        return False
