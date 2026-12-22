"""
LC 217 - Contains Duplicate
Idea: Use a set to track seen elements.
Time: O(n)
Space: O(n)
Mistakes I made: So i used `check = []` which creates a list which is O(n) for checking if an element exists in it. Using a set is O(1) for checking existence.

"""

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        
        check = set()

        for i in nums:
            if i not in check:
                check.add(i)
            else: 
                return True
        return False
