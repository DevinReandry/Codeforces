import sys
import math
from collections import defaultdict, Counter, deque

input = sys.stdin.readline

def main():
    brp, loh = map(int, input().split())
    arr = list(map(int, input().split()))
    lolos = arr[loh - 1]
    a = 0
    b = 0
    for x in arr:
        if x >= lolos and x > 0:
            b += 1
        a += 1
    print(b)

main()

#158A