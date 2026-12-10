def is_anagram(word1: str, word2: str) -> bool:
    """Returns True if the two words are anagrams of each other and returns False otherwise."""
    if word1.strip() == "" or word2.strip() == "":
        return False

    normalized_word1 = word1.strip().lower().replace(" ", "")
    normalized_word2 = word2.strip().lower().replace(" ", "")

    word1_dict = {}
    word2_dict = {}

    for char in normalized_word1:
        if char in word1_dict:
            word1_dict[char] += 1
        elif char not in word1_dict:
            word1_dict[char] = 1

    for char in normalized_word2:
        if char in word2_dict:
            word2_dict[char] += 1
        elif char not in word2_dict:
            word2_dict[char] = 1

    if word1_dict == word2_dict:
        return True
    return False


def group_anagrams(words: list[str]) -> list[list]:
    """Groups a list of words into sublists of anagrams of each other."""
    pass