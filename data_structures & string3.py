# create a list of numbers from 1 to 10
numbers = list(range(1, 11))
print("original list:", numbers)

# extract the first five elements
first_five_element = numbers[:5]

# reverse the extracted elements
reverse_list = first_five_element[::-1]

# print both lists
print("extracted list:",first_five_element)
print("reversed list:", reverse_list)
