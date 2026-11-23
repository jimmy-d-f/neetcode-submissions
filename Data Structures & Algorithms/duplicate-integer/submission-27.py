class Solution:
    def hasDuplicate(self, nums: list[int]) -> bool:
        myList = list()

        for num in nums:
            if num in myList:
                return True
            myList.append(num)
        
        return False