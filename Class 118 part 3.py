import array as arr

array_num = arr.array('i',[1,3,5,3,7,9,3])
print("Original array: "+str(array_num))

print("Number of occurences of number 3 in thesid array: "+str(array_num.count(3)))

array_num.reverse()
print("Reverse the order of the items:")
print(str(array_num))

array_num.insert(3,17)
print(str(array_num))

array_num.append(88)
print(str(array_num))

array_num.pop(3)
print(str(array_num))

array_num.remove(5)
print(str(array_num))