words = ["claude", "grok", "chatgpt"]
upper_words = map(str.upper, words)
print(list(upper_words))

def is_long(word):
    return len(word) > 4

print(list(filter(is_long, words)))
