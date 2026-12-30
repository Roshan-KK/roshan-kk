s = input()
cnt = 0
l = []
n = len(s)
def find(s):
    if s[0] == s[-1]:
        return True
    else:
        return False
res = set()
for j in range(len(s)):
    st = j
    for i in range(len(s)+1):
        if s[st:i].isalpha():
            l.append(s[st:i])
for i in l:
    if find(i):
        res.add(i)
for i in res:
    print(i)
    cnt += 1
print(cnt)
