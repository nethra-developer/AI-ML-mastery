words = ["claude", "grok", "chatgpt"]
print([word.upper() for word in words])
print([word for word in words if len(word) > 4])
print({word : len(word) for word in words})