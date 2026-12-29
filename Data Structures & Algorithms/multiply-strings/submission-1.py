class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"

        # Reverse so index 0 is the units digit
        a = num1[::-1]
        b = num2[::-1]

        # Max possible digits of the product
        res = [0] * (len(a) + len(b))

        for i in range(len(a)):
            for j in range(len(b)):
                mul = int(a[i]) * int(b[j])
                res[i + j] += mul
                res[i + j + 1] += res[i + j] // 10   # propagate carry
                res[i + j] %= 10                      # keep the digit

        # Strip leading zeros (they sit at the high end, i.e. the tail)
        while len(res) > 1 and res[-1] == 0:
            res.pop()

        # Back to normal order and to string
        return "".join(str(d) for d in reversed(res))