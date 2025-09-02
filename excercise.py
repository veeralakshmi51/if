a=['apple','banana','cherry','dates']
print(a)
print(len(a))

print(dir(a))

a.append(['amla','beetroot','carrot'])
print(a)

a.append(['1','2','3','4'])
print(a)

print(a[0])
print(a[4][0])


b=['one','two','three','four']
print(b)

print(b.clear())
print(b)


print("Counting")
c=['one','two','three','one','four','two','one','five','one','ten','one','two','three','one','five','four']
d=c.count('one')
print(d)
print(c.index("five"))

#remove list
print("Remove list")
print(c.remove("ten"))
print(c)

#reverse
print("Reverse List")
print(c.reverse())
print(c)


print("Sorting")
print(c.sort())
print(c)
