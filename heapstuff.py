from collections import Counter
import heapq

text = "hello world"
frequency = Counter(text)

heap = [[count, char] for char, count in frequency.items()]
heapq.heapify(heap)

print(heap)

