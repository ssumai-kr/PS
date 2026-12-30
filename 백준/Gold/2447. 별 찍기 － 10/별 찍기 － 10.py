import sys

def star(n):
    if n == 1:
        return ['*']
    s = star(n // 3)                            # 크기 N/3 패턴
    top = [r * 3 for r in s]                    # 블록 3개 나란히
    mid = [r + ' ' * (n // 3) + r for r in s]   # 가운데는 공백
    return top + mid + top

n = int(sys.stdin.readline())
print('\n'.join(star(n)))