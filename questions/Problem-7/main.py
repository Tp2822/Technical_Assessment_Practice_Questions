def encode(text: str) -> str:
    """Compress consecutive repeated characters 
    as the character followed by its count."""
    if text == "":
        return ""
    if not text.isalpha():
        raise ValueError("Text must only contain letters!")
    
    no_repeats_list = []
    result = ""

    for char in text:
        if char not in no_repeats_list:
            no_repeats_list.append(char)
            occurrences = text.count(char)
            result += f"{char}{occurrences}"

    return result


def decode(text: str) -> str:
    """Decode a run-length encoded string."""
    result = ""
    i = 0

    while i < len(text):
        char = text[i]
        i += 1

        digits = ""
        while i < len(text) and text[i].isdigit():
            digits += text[i]
            i += 1

        result += char * int(digits)

    return result




if __name__ == "__main__":
    print(encode("a"*12))
    print(decode("a3b1c2d4"))
    print(decode("a12b2"))
    