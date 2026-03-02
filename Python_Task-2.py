#1. Saparate the odd and even number from the list and store it in respective lists
List = [10, 501, 22, 37, 100, 999, 87, 351]                # Given pyton list with the elements
Even = []                                                  # Empty list to store even numbers
Odd = []                                                   # Empty list to store odd numbers

for num in List:                                           # This loop iterates each element in the loop and check for even or odd number
    if num % 2 == 0:
        Even.append(num)                                   # If the number is even store it in even number list
    else:
        Odd.append(num)                                    # If the number is odd store it in odd number list

print (Even)                                               # printing both the list
print (Odd)

#2. Find the prime numbers from the list and store it in the saparate list
List1 = [10, 501, 22, 37, 100, 999, 87, 351]               # Given pyton list with the elements
prime_numbers = []                                         # Empty list to store Prime numbers

for num in List1:                                           # For loop to iterate each element
    if num <=1 :                                            # To check the number is <=1
        continue
    is_prime = True

    for i in range(2, int(num**0.5) + 1):                  # To check whether the number is a prime number
        if num % i == 0:
            is_prime = False
            break
    if is_prime == True:
         prime_numbers.append(num)                         # The number is a prime number and appending in to the list
print (prime_numbers)                                      # Printing the list

#3. Find out the Happy numbers present in the given python list
List3 = [10, 501, 22, 37, 100, 999, 87, 351]                 # Given pyton list with the elements
Happy_Numbers = []
def is_happy(n, seen=None):                                  #  Function to check whether the element is seen are not
    if seen is None:
        seen = set()

    if n == 1:
        return True
    if n in seen:
        return False

    seen.add(n)

    total = sum(int(digit)**2 for digit in str(n))
    return is_happy(total, seen)

count = 0

for num in List3:                                          # For loop to iterare each element and check it is happy and store it
    if is_happy(num):
        Happy_Numbers.append(num)
        count += 1
    else:
        continue

print(Happy_Numbers)                                       #  Printing the happy numbers list

#4. Write a Python program to find the sum of the first and last digit of an integer.

Number = (input("Enter a number: "))                        # Getting the integer for the user
FirstNumber = int(Number[0])                                # assigning the first number
LastNumber = int(Number[-1])                                # assigning the last number
print(FirstNumber+LastNumber)                               # Sum of first and last number and print it

#5. how can i use python to find all the ways to make rs10 with 1rs, 2rs, 5rs, 10 rs
coins = [1, 2, 5, 10]
target = 10

result = []

def find_ways(index, current, total):                  # If total equals target, store the combination

    if total == target:
        result.append(current.copy())
        return


    if total > target or index == len(coins):          # If total exceeds or no more coins left
        return

                                                       # Include current coin
    current.append(coins[index])
    find_ways(index, current, total + coins[index])

                                                       # Backtrack (remove last coin)
    current.pop()

                                                        # Exclude current coin, move to next
    find_ways(index + 1, current, total)


find_ways(0, [], 0)

print("Total ways:", len(result))
for way in result:
    print(way)


#6. Find the duplicate elements common in all three lists.

list1 = [1, 2, 3, 4, 5, 6]
list2 = [4, 5, 6, 7, 8]
list3 = [0, 4, 5, 9, 6]

duplicates = set(list1) & set(list2) & set(list3)            # using set method finding the common elements in all three lists

print("Common elements in all three lists:", duplicates)

#7. Write a Python program to find the first non-repeating element in a given list of integers.


def first_non_repeating(arr):                 # Function to find the first non return value
    frequency = {}                            # frequency will store each element from the list arr as the key and its count as the value.
    for num in arr:                           # for loop to iterate each element in arr and get its count
        if num in frequency:
            frequency[num] += 1

        else:
            frequency[num] = 1

    for num in arr:                           # for loop to get the first non repeated value
        if frequency[num] == 1:
            return num
    return None


arr = [4, 5, 6, 4, 7, 8, 6, 5]                                                    # input arr
result = first_non_repeating(arr)                                                 # calling the function by passing the arr as the parameter
if result is not None:                                                            # If condition to check and print the first non repeated value
    print(f"There is the first non repeating values in the Array {result}")
else:
    print("There is no non repeting integers")                                    # print statement if no repeated elements are fount

#8. Write a Python program to find the minimum element in a rotated and sorted list.

def find_minimum_value(sorted_arr):                    # Function to get the minimum value
    return sorted_arr[0]                               # getting the 0th index value of sorted_arr


arr = [100, 50, 60, 80, 20, 10, 40]                    # input array
sorted_arr = sorted(arr)                               # sorting the input array
result = find_minimum_value(sorted_arr)                # calling the function by sending the sorted arr as parameter
print(f"The minimum value is {result}")                # printing the minimum value

#9. find the triplet whose sum equals 59:

nums = [10, 20, 30, 9]                                  # input arr
target = 59
found = False


for i in range(len(nums)):                                # For loop to check all possible triplets
    for j in range(i + 1, len(nums)):
        for k in range(j + 1, len(nums)):
            if nums[i] + nums[j] + nums[k] == target:
                print("Triplet found:", nums[i], nums[j], nums[k])      #if the values == 59 print it
                found = True

if not found:
    print("No triplet found with the given sum.")

#10. Python program to check if there is a sub-list
nums = [4, 2, -3, 1, 6]

found = False
                                                         # Check all possible subarrays
for i in range(len(nums)):
    current_sum = 0
    for j in range(i, len(nums)):
        current_sum += nums[j]

        if current_sum == 0:
            print("Sub-list with sum 0 found from index", i, "to", j)
            found = True
            break

    if found:
        break

if not found:
    print("No sub-list with sum 0 exists.")











































