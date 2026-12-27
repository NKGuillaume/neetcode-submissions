class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res=[]
        tempres=[]
        if not nums:
            return [[]]
       
        for i in nums:
            new= [i]
            copy=[]
            tempres=[]

            for r in res:

                if res:
                    
                    temp= r + new
                    tempres.append(temp)

            res= res + tempres
            res.append(new)
        res.append([])

        return res 
