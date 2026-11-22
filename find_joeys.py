def findJoeys(word, synonyms):
    result = []
   
    for synonym in synonyms:
        synonym_len = len(synonym)
        word_len = len(word)
        if synonym_len > word_len:
            continue 
        i = j = 0
        while i < word_len and j < synonym_len:
            if synonym[j] == word[i]:
                j += 1
                i += 1
            else:
                i += 1
        if j == synonym_len:
            result.append(synonym)
    return result

assert findJoeys("blossom", ["flower", "bloom"]) == ["bloom"]
assert findJoeys("chocolate", ["cocoa", "candy"]) == ['cocoa']
assert findJoeys("cat", ["feline"]) == []