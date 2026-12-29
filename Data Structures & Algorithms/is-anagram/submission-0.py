class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_res = {}
        t_res = {}
        if len(s) != len(t):
            return False

        for x in s:
            if x in s_res:
                s_res[x] += 1
            else:
                s_res[x] = 1
        for y in t:
            if y in t_res:
                t_res[y] += 1
            else:
                t_res[y] = 1

        if s_res == t_res:
            return True
        else:
            return False

        