'''
Bubble Sort Algorithm Implementation in Python
Bubble Sort is a simple sorting algorithm that repeatedly steps through the list,
compares adjacent elements and swaps them if they are in the wrong order.

The process is repeated until the list is sorted.

Bubble SOrt Steps:
1. Compare the first two elements of the list.
2. If the first element is greater than the second element, swap them.
3. Move to the next pair of elements and repeat the process until the end of the list
4. After the first pass, the largest element will be at the end of the list.
5. Repeat the process for the remaining unsorted elements until the entire list is sorted.
'''
# import random

def bubble_sort(array):
    n = len(array)

    for i in range(n):
        for j in range(0, n - i - 1): #prevents outbound errors
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j] #swap elements 
    
    return array


# example usage

# Python script to autoenerate list for trying out. Uncomment `import random` above
# random_list =  [random.randint(1, 100) for _ in range(10)]
# print(random_list)

numbers = [37, 43, 11, 44, 66, 5, 30, 62, 56, 42]

print(f"Original Array:  {numbers}")

sorted_numbers = bubble_sort(numbers)

print(f"Sorted Array:  {sorted_numbers}")