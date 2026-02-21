txt = "Hello world"
freq = {}

for char in txt:
    if char in freq:
        freq[char] += 1
    else:
        freq[char] = 1

print(freq)
