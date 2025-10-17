list1=["nima","sina","ali","reza","muhammad"]
list1.append("zahra")
list1.append("fatemeh")
list1.append("maryam")
print(list1)

ber=input("kirit: ")
list1.remove(ber)
print(list1)


print(list1.sort(reverse=True))
print(list1)


list2=["what","is","your","name"]
print(list2+list1)

list1.clear()
print(list1)