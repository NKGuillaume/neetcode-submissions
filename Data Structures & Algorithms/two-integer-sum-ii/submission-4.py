class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        r=0
        end= len(numbers)-1
        while r <end:
            f=numbers[r]
            s=numbers[end]
            if (f + s) == target:
                return [r +1, end +1 ]
            elif (f + s ) > target:
                end-=1
            else:
                r+=1
        return []