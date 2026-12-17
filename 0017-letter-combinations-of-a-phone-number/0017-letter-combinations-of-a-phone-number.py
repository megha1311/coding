class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        if not digits:
            return
        mapping = {
            "2" :"abc",
            "3" :"def",
            "4" :"ghi",
            "5" :"jkl",
            "6" :"mno",
            "7" :"pqrs",
            "8" :"tuv",
            "9" :"wxyz",

        }
        def solve(op,i,ans):
            if i == len(digits):
                ans.append(op)
                return
            cur = digits[i]
            for ch in mapping[cur]:
                op = op+ch
                solve(op,i+1,ans)
                op = op[:-1]
        ans = []
        op = ""
        solve(op,0,ans)
        return ans  
