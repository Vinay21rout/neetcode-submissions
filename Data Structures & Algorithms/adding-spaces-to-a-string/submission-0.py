class Solution:
    def addSpaces(self, s: str, spaces: List[int]) -> str:


        i = 0
        j = 0
        new = []

        while i < len(s):
            if j < len(spaces) and i == spaces[j]:
                new.append(" ")
                j += 1

            new.append(s[i])
            i += 1

        s1 = "".join(new)
        return s1