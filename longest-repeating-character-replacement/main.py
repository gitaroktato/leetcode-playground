# 424. Longest Repeating Character Replacement
# You are given a string s and an integer k. You can choose any character of the string and change it to any other uppercase English character. You can perform this operation at most k times.
# Return the length of the longest substring containing the same letter you can get after performing the above operations.
# Example 1: s = "ABAB", k = 2 -> Output: 4 (Replace the two 'A's with two 'B's or vice versa.)
# Example 2: s = "AABABBA", k = 1 -> Output: 4 (The substring "BBBB" has the longest repeating letters, which is 4.)
# Constraints: 1 <= s.length <= 10^5; s consists of only uppercase English letters; 0 <= k <= s.length
from operator import itemgetter


class CharacterSet:
    def __init__(self):
        self.charsdict: dict[str, int] = {}
        self.chars = 0

    def append(self, char: str):
        self.charsdict[char] = self.charsdict.get(char, 0) + 1
        self.chars += 1

    def remove(self, char: str):
        if char in self.charsdict:
            self.charsdict[char] = self.charsdict[char] - 1
            if self.charsdict[char] == 0:
                del self.charsdict[char]
        self.chars -= 1

    def other_occurences(self, max_key: str):
        return self.chars - self.charsdict.get(max_key, 0)

    # Optimization: administer with append
    def mostly_occured(self) -> tuple:
        max_key = max(self.charsdict, key=self.charsdict.get)  # # pyright: ignore
        return (max_key, self.charsdict[max_key])


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        charset = CharacterSet()
        max_consecutive = 1
        window_left = 0
        window_right = 0
        charset.append(s[window_left])
        while window_right <= len(s) - 1:
            mostly_occurred = charset.mostly_occured()
            others = charset.other_occurences(mostly_occurred[0])
            if others <= k:
                max_consecutive = max(mostly_occurred[1] + others, max_consecutive)
                window_right += 1
                if window_right <= len(s) - 1:
                    charset.append(s[window_right])
            else:
                charset.remove(s[window_left])
                window_left += 1
        return max_consecutive
