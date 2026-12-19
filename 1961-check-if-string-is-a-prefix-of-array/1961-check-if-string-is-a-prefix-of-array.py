class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        str = ""
        for word in words:
            str += word
            if str == s:
                return True
            if len(str)>= len(s):
                return False
        return False