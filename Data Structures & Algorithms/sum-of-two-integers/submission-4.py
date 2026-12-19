class Solution:
    def getSum(self, a: int, b: int) -> int:
        s, c_in = 0, 0
        mask = 0xFFFFFFFF
        for i in range(32):
            last_a, last_b = (a>>i)&1, (b>>i)&1
            s |= (last_a ^ last_b ^ c_in) << i
            c_in = (last_a & last_b) | ((last_a ^ last_b) & c_in)
        
        if s>0x7FFFFFFF:
            s = ~(s ^ mask)
        
        return s