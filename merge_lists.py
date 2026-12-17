def merge_lists(firstlist , secondlist):

    merged_list = []

    for i in range(max(len(firstlist) , len(secondlist))):

        if i < len(firstlist):

            merged_list.append(firstlist[i])

        if i < len(secondlist):

            merged_list.append(secondlist[i])

    return merged_list

print(merge_lists([1, 2, 3], ['a', 'b', 'c']))
print(merge_lists([1, 2, 3, 4, 5], ['a', 'b', 'c']))


