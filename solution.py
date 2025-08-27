class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:

        if len(s1) == 0 and len(s2) == 0 and len(s3) > 0:
            return False

        def backtrack(s1, s2, s3, ind) -> bool:
            if ind > len(s3) - 1 and len(s1) == 0 and len(s2) == 0:
                return True
            elif ind > len(s3) - 1:
                return False
                
            c = s3[ind]

            if len(s1) == 0 and len(s2) > 0:
                if s2[0] == c:
                    return backtrack([], s2[1:], s3[:], ind + 1)
                else:
                    return False
            elif len(s1) > 0 and len(s2) == 0:
                if s1[0] == c:
                    return backtrack(s1[1:], [], s3[:], ind + 1)
                else:
                    return False
            elif len(s1) == 0 and len(s2) == 0:
                if ind != len(s3):
                    return False
                return True

            if c != s1[0] and c != s2[0]:
                return False
            elif c == s1[0] and c == s2[0]:
                return backtrack(s1[1:], s2[:], s3[:], ind + 1) or backtrack(s1[:], s2[1:], s3[:], ind + 1)
            elif c == s1[0]:
                return backtrack(s1[1:], s2[:], s3[:], ind + 1)
            elif c == s2[0]:
                return backtrack(s1[:], s2[1:], s3[:], ind + 1)
        
        return backtrack(s1, s2, s3, 0)