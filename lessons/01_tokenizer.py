# Lesson 01 - Text ko numbers mein badlo, phir wapas text banao.

text = "banana"

# set duplicates hataata hai. sorted se IDs ka order fix rehta hai.
chars = sorted(set(text))
char_to_id = {char: i for i, char in enumerate(chars)}


def encode(word):
    return [char_to_id[char] for char in word]


def decode(ids):
    return "".join(chars[i] for i in ids)


if __name__ == "__main__":
    ids = encode(text)
    print("Vocabulary:", char_to_id)
    print("Token IDs:", ids)
    print("Decoded:", decode(ids))
    assert decode(ids) == text
