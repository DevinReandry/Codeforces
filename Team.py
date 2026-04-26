import sys
import math
from collections import defaultdict, Counter, deque

input = sys.stdin.readline

def main():
    brp = int(input())
    b = 0
    for i in range (brp):
        a = map(int, input().split())
        if sum(a) >= 2:
            b += 1
    print(b)

main()

#231A