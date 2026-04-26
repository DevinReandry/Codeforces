import sys
import math
from collections import defaultdict, Counter, deque

input = sys.stdin.readline

def main():
    brp = int(input())

    for i in range (brp):
        word = input().strip()
        pjg = len(word)
        if pjg > 10:
            print(f"{word[0]}{pjg - 2}{word[-1]}")
        else:
            print(word)

main()

#71A