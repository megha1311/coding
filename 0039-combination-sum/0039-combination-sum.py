class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        def solve(op,i,target):
            if target == 0:
                ans.append(op.copy())
                return
            if target<0:
                return    
            for j in range(i,len(candidates)):
                op.append(candidates[j])
                solve(op,j,target-candidates[j])
                op.pop()
        ans = []
        op = []
        solve(op,0,target)
        return ans