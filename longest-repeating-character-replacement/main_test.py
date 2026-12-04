from main import CharacterSet, Solution


def test_main_with_all_matching():
    sol = Solution()
    res = sol.characterReplacement("AAAAA", 0)
    assert res == 5


def test_main():
    sol = Solution()
    res = sol.characterReplacement("AAB", 1)
    assert res == 3


def test_main_with_xy():
    sol = Solution()
    res = sol.characterReplacement("XYYX", 2)
    assert res == 4


def test_main_with_longer_text():
    sol = Solution()
    res = sol.characterReplacement("AAABABB", 1)
    assert res == 5


def test_main_with_k1_and_jump():
    sol = Solution()
    res = sol.characterReplacement("AABABBAABAA", 1)
    assert res == 5


def test_trick_invariants():
    sol = Solution()
    res = sol.characterReplacement("AAAB", 0)
    assert res == 3


def test_with_letters_to_jump():
    sol = Solution()
    res = sol.characterReplacement("ABBB", 2)
    assert res == 4


def test_with_one_character():
    sol = Solution()
    res = sol.characterReplacement("A", 1)
    assert res == 1


def test_charset_windows():
    chrset = CharacterSet()
    chrset.append("A")
    chrset.append("A")
    chrset.append("B")
    res = chrset.mostly_occured()
    assert res == ("A", 2)

    chrset.append("C")
    others = chrset.other_occurences(res[0])
    assert others == 2
