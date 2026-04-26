import sys
import math
from collections import defaultdict, Counter, deque

input = sys.stdin.readline

def main():
    p, l, k = map(int, input().split())
    a = (p + k - 1) // k
    b = (l + k - 1) // k
    t = a * b
    print(t)

main()

#1A