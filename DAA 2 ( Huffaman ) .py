
import heapq

# Create a node for Huffman Tree
class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq


# Generate Huffman Codes
def generate_codes(root, code):
    if root is None:
        return

    if root.char is not None:
        print(root.char, ":", code)
        return

    generate_codes(root.left, code + "0")
    generate_codes(root.right, code + "1")


# Main program
text = input("Enter a string: ")

# Calculate frequency of each character
freq = {}
for char in text:
    freq[char] = freq.get(char, 0) + 1

# Create a min heap
heap = []
for char in freq:
    heapq.heappush(heap, Node(char, freq[char]))

# Build Huffman Tree
while len(heap) > 1:
    left = heapq.heappop(heap)
    right = heapq.heappop(heap)

    new_node = Node(None, left.freq + right.freq)
    new_node.left = left
    new_node.right = right

    heapq.heappush(heap, new_node)

# Generate Huffman Codes
root = heap[0]

print("\nHuffman Codes:")
generate_codes(root, "")
