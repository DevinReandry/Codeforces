import sys
input = sys.stdin.readline

def main():
    kg = int(input())

    if kg % 2 == 0 and kg > 2:
        print('YES')
    else:
        print('NO')

main()

#4A