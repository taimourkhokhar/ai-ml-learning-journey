# Input: s = "abcd", t = "abcde"
# Output: "e"

s ="abcd"
t="abcde"
# s=set(s)
# t=set(t)
# res="".join(t.difference(s))
# print(res)

# ls=[]
# for i in s:
#     ls.append(i)
# for i in t:
#     if i not in ls:
#         print(i)
#     else:
#         print("")
slen=len(s)
tlen=len(t)
minimum=min(slen,tlen)
print(t[minimum:])