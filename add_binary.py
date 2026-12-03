class Solution:
    def addBinary(self, a: str, b: str) -> str:
        if a == "0" and b == "0":return "0"
        a_num = 0
        b_num = 0
        for i in range(len(a)-1,-1,-1):
            if a[i] == "1":
                a_num += 2 ** ((len(a)-1)-i)
        
        for i in range(len(b)-1,-1,-1):
            if b[i] == "1":
                b_num += 2 ** ((len(b)-1)-i)

        num = a_num + b_num
        binary_str = ""
        while num != 0:
            rem = num % 2
            binary_str += str(rem)
            num = num // 2

        return binary_str[::-1]
