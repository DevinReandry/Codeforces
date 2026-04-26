import sys
import math
from collections import defaultdict, Counter, deque

input = sys.stdin.readline

def main():
    brp = int(input())
    a = 0
    for x in range (brp):
        x = input()
        if "++" in x:
            a += 1
        elif "--" in x:
            a -= 1
    print(a)
main()

#282A