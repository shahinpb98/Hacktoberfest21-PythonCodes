from utils.wordgames import is_solved, mask_word


def test_masking_and_solution():
    assert mask_word("cat", {"a"}) == "_a_"
    assert mask_word("cat", {"a"}, "-") == "-a-"
    assert not is_solved("cat", {"a", "c"})
    assert is_solved("cat", {"c", "a", "t"})
