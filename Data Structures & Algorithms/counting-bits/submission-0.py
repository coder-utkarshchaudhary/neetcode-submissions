class Solution:
    def countBits(self, n: int) -> List[int]:
        cnts = []
        for i in range(0,n+1):
            cnt=0
            while i:
                cnt+=i&1
                i>>=1
            cnts.append(cnt)
        
        return cnts