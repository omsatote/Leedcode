class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        n = len(s)
        i = 0
        for w in words:
            m = len(w)
            if i + m > n or not s.startswith(w, i):
                return False
            i += m
            if i == n:
                return True
        return False