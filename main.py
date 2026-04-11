
# Q1: Separate Even and Odd Numbers
numbers = [10, 501, 22, 37, 100, 999, 87, 351]
even = [n for n in numbers if n % 2 == 0]
odd = [n for n in numbers if n % 2 != 0]
print("Even:", even)
print("Odd:", odd)

# -------------------------------

# Q2: Prime Numbrs in List
def is_prime(n):
    if n < 2: return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0: return False
    return True

prime = [n for n in numbers if is_prime(n)]
print("Prime Numbers:", prime, "Count:", len(prime))

# -------------------------------
# Q3: Happy Numbers
def is_happy(n):
    viewed = set()
    while n != 1 and n not in viewed:
        viewed.add(n)
        n = sum(int(d)**2 for d in str(n))
    return n == 1

happy_nums = [n for n in numbers if is_happy(n)]
print("Happy Numbers:", happy_nums, "Count:", len(happy_nums))

# -------------------------------
# Q4: Sum of First and Last Digit
def sum_first_last(num):
    s = str(num)
    return int(s[0]) + int(s[-1])

print("Sum of first and last digit of 12345:", sum_first_last(12345))

# -------------------------------
# Q5:find the path to get Rs.10
possible_path = []
for i in range(11):
    for j in range(6):
        for k in range(3):
            for l in range(2):
                if i*1 + j*2 + k*5 + l*10 == 10:
                    possible_path.append((i,j,k,l))
print("Ways to get Rs.10:", possible_path)

# -------------------------------
# Q6: Duplcates in 3 Lists
list1 = [1,2,3,4]
list2 = [3,4,5,6]
list3 = [4,6,7,8]
duplicates = set(list1) & set(list2) & set(list3)
print("Duplicates:", duplicates)

# -------------------------------
# Q7: First Non-Repeat digit
lst = [10, 501, 22, 37, 100, 999, 87, 351]
for n in lst:
    if lst.count(n) == 1:
        print("First non-repaet number:", n)
        break

# -------------------------------

# Q8: Minimum element in a rated and sorted list

numbers = [10, 501, 22, 37, 100, 999, 87, 351]

rated_sorted = sorted(numbers)
minimum = rated_sorted[0]

print("Sorted list:", rated_sorted)
print("Minimum elemnt:", minimum)


# -------------------------------

# Q9: Triplet Sum=59
arr = [10,20,30,9]
to_get = 59
found = []
for i in range(len(arr)):
    for j in range(i+1,len(arr)):
        for k in range(j+1,len(arr)):
            if arr[i]+arr[j]+arr[k] == to_get:
                found.append((arr[i],arr[j],arr[k]))
print("Triplet sum=59:", found)

# -------------------------------

# Q10: Sub-list with Sum Zero
arr2 = [4,2,-3,1,6]
found_zero = False
for i in range(len(arr2)):
    s = 0
    for j in range(i,len(arr2)):
        s += arr2[j]
        if s == 0:
            found_zero = True
            break
print("Sub-list with sum zero=0:", found_zero)
