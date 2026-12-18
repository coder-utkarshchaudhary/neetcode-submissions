class Solution:
    def getSum(self, a: int, b: int) -> int:
        mask = 0xFFFFFFFF
        s, c = 0, 0
        for i in range(32):
            l_a, l_b = (a>>i)&1, (b>>i)&1
            bit = (l_a ^ l_b ^ c)
            c = (l_a&l_b) or (c & (l_a^l_b))
            if bit:
                s |= (1<<i)
        
        if s > 0x7FFFFFFF:
            s = ~(s ^ mask)
        return s