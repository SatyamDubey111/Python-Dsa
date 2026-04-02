import array as array

val = array.array('i', [1,2,3,4,5])

val = array.array('d', [1,2,3,4,5,6.5])

# val = array.array('u', ['a','b','c','d',])
val.reverse()

print(val)
print(val.typecode)

# val.reverse()

# for i in range(0, len(val)):
#     print(val[i], end=" ")
val.insert(1,47)
val.append(100)
val[2] = 200   # override
print(val)

#  ek naya array banana hai aur jitna bhi puraana araray ka element hai usko naye array me import karna hai 

copy Array =array(val.typecode,(x for x in val))

for i in range (0, len(val)):
    print(val[i], end=" ")