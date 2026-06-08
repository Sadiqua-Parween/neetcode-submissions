class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dic = dict()
        for i in nums:
            if i in dic:
                dic[i]+= 1
            else:
                dic[i] = 1
        # print(dic)
        
        for i in dic:
            if dic[i] > 1:
                return True
        return False
    

            
        