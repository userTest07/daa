import heapq


class Node:
  def __init__(self, char, freq, left = None, right = None):
    self.char = char
    self.freq = freq
    self.left = left
    self.right = right
    self.huff = ''

  def __lt__(self, nxt):
    return self.freq < nxt.freq
  
def print_nodes(node, val=''):
    new_val = val + str(node.huff)
    if node.left:
        print_nodes(node.left, new_val)
    if node.right:
        print_nodes(node.right, new_val)
    if not node.left and not node.right:
        print(f"{node.char} -> {new_val}")

if __name__ == "__main__":

  n  = int(input('Enter the number of characters: '))

  chars = []
  freq = []

  for i in range(n):
    ch = input(f"Enter the character {i+1}: ")
    fq = int(input(f"Enter the freq of {ch}: "))

    chars.append(ch)
    freq.append(fq)
  
  heap = []

  for i in range(len(chars)):
    heapq.heappush(heap, Node(char=chars[i], freq=freq[i]))
  
  while len(heap) > 1:
    left = heapq.heappop(heap)
    right = heapq.heappop(heap)

    left.huff = 0
    right.huff = 1

    new_node = Node(char=left.char + right.char, freq=left.freq+right.freq, left=left, right=right)
    heapq.heappush(heap, new_node)

  print_nodes(heap[0])