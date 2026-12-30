s = input()
cnt = 0
l = []
n = len(s)

def find(s):
    vcnt = 0
    for i in s:
        if i in "AEIOUaeiou":
            vcnt += 1

    ccnt = len(s) - vcnt

    if vcnt == ccnt:
        return True
    else:
        return False

for j in range(len(s)):
    st = j
    for i in range(len(s)+1):
        if s[st:i].isalpha():
            l.append(s[st:i])

for i in l:
    if find(i):
        print(i)
        cnt += 1

print(cnt)
