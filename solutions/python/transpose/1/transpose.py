def transpose(text):
    # Return the transpose of a string as a string.
    # Edge cases: empty string; a single line; only spaces
    lines = text.split("\n")
    max_len_word = len(max(lines, key=len))
    padded_lines = [word.ljust(max_len_word, "*") for word in lines]
    tranposed_lines = list(zip(*padded_lines))
    joined_words = ["".join(word_tuple).rstrip("*").replace("*"," ") for word_tuple in tranposed_lines]
    return "\n".join(joined_words)