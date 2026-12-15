import heapq
from collections import Counter

class Node:
    def __init__(self,char,freq):
        self.char=char
        self.freq=freq
        self.left=None
        self.right=None
    
    def __lt__(self,other):
        return self.freq<other.freq
    


def huffman(text):
    frequency=Counter(text)
    heap=[]

    for char ,freq in frequency.items():
        heapq.heappush(heap,Node(char,freq))

    
    while len(heap)>1:
        left=heapq.heappop(heap)
        right=heapq.heappop(heap)

        newNode=Node(None,left.freq+right.freq)
        newNode.left=left
        newNode.right=right
        heapq.heappush(heap,newNode)

    return heap[0]


def  generate(root,code,codes):
    if root is None:
        return
    if root.char is not None:
        codes[root.char]=code if code else "0"
        return
    
    generate(root.left,code+"0",codes)
    generate(root.right,code+"1",codes)


def printTree(root, level=0):
    if root is None:
        return

    indent = "    " * level

    if root.char is not None:
        print(f"{indent}{root.char} ({root.freq})")
    else:
        print(f"{indent}* ({root.freq})")

    printTree(root.left, level + 1)
    printTree(root.right, level + 1)

text="yash"
root=huffman(text)
codes={}

generate(root,"",codes)

for char ,freq in codes.items():
    print(char,":",freq)

encoded="".join(codes[char] for char in text)
print(encoded)

printTree(root)