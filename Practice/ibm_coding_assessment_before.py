# 1. Find the first non-repeating character in a string
s = "swiss"
seen = {}
result = ''
for char in s:
    seen[char] = seen.get(char,0) + 1

for char in s:
    if seen[char] == 1:
        result = char
        break
print(seen)
print(result)

# 2. Find duplicate elements in a list without using set()
arr = [1,1,2,2,3,4,3,5,4,4,6,7,8,9,5,5]

seen = []
duplicate = []

for item in arr:
    if item not in seen:
        seen.append(item)
    else:
        if item not in duplicate:
            duplicate.append(item)
print(seen)
print(duplicate)


# 2nd solution: using dictionary ( Fastest O(n) time )
count = {}
duplicates = []

for item in arr:
    count[item] = count.get(item,0) + 1
    if count[item] == 2:
        duplicates.append(item)

print(duplicates)
print(count)

# 3rd solution: using Counter
from collections import Counter

count = Counter(arr)
duplicates = []
for key in count:
    if count[key] > 1:
        if key not in duplicates:
            duplicates.append(key)

print(duplicates)



# 3. Reverse words in a sentence without using reverse()

sentence = "Suman Kalyan Samanta"

words = sentence.split()

sentence = " ".join(words[::-1])

print(sentence)


# 2nd solution: without using any helper methods
sentence = "Suman Kalyan Samanta"
word = ""
reversed_sentence = ""

for char in sentence:
    if char!= " ":
        word += char

    else:
        if word:
            reversed_sentence = word + (" " + reversed_sentence if reversed_sentence else "")
            word = ""
if word:
    reversed_sentence = word + (" " + reversed_sentence if reversed_sentence else "")

print(reversed_sentence)


# 4. Longest Substring without repeating characters
# Sliding window method
s = "CADBZABCD"

n = len(s)
left = 0
right = 0
maxi = 0
my_dict = {}

while right < n:
    if s[right] in my_dict:
        left = max(left, my_dict[s[right]]+1)
    my_dict[s[right]] = right
    maxi = max(maxi, right-left+1)
    right += 1
print(maxi)


# 4. Find two numbers whose sum equals a target

def two_sum(arr, target):
    seen = {}
    for index, value in enumerate(arr):
        compliment = target - value
        if compliment in seen:
            return index, seen[compliment]
        seen[value] = index
    return -1, -1


arr = [2, 7, 11, 15]
target = 26

index1, index2 = two_sum(arr, target)
print("Indexes are: ", index1, index2)


# 5. Merge two sorted arrays without using sort()

arr1 = [1, 3, 5, 7, 9, 10]
arr2 = [2, 4, 6, 8, 10]

result = []
n = len(arr1)
m = len(arr2)

i = 0
j = 0

while i < n and j < m:
    if arr1[i] < arr2[j]:
        result.append(arr1[i])
        i += 1
    elif arr2[j] < arr1[i]:
        result.append(arr2[j])
        j += 1
    else:
        result.extend([arr1[i], arr2[j]])
        i += 1
        j += 1

while i < n:
    result.append(arr1[i])
    i += 1

while j < m:
    result.append(arr2[j])
    j += 1

print(result)



# 6. Maximum Subarray Sum
def max_subarray_sum(arr):
    current_sum = 0
    max_sum = 0

    for num in arr:
        current_sum += num
        if current_sum < 0:
            current_sum = 0
        max_sum = max(current_sum, max_sum)


    return max_sum

arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
result = max_subarray_sum(arr)
print(result)

# 7. Maximum  Sum subarray of size K

def max_subarray_sum_size_k(arr, k):
    n = len(arr)
    if k < 1 or k > n:
        raise ValueError
    current_sum = sum(arr[0:k])
    maximum_sum = current_sum

    for i in range(k,n):
        current_sum += arr[i] - arr[i-k]
        maximum_sum = max(maximum_sum, current_sum)

    return maximum_sum

arr = [2, 1, 5, 1, 3, 2]
result = max_subarray_sum_size_k(arr, 3)
print(result)

# 8. Group anagrams from a list of string
# use dictionary to store key value pairs. key is the allcharacters in sorted form and
# values are whatever the words matching the same letter contains. Then return the list of list at the end

from collections import defaultdict
def group_anagrams(words):
    anagram_map = defaultdict(list)
    for word in words:
        key = "".join(sorted(word))
        anagram_map[key].append(word)
    print(anagram_map)
    return list(anagram_map.values())


words = ["eat", "tea", "tan", "ate", "nat", "bat"]
result = group_anagrams(words)
print(result)


# 9. Find the intersection of two arrays


def intersection_two_array(nums1, nums2):
    result = list(set(nums1) & set(nums2))
    return result


nums1 = [4, 9, 5, 9]
nums2 = [9, 4, 9, 8, 4]
result = intersection_two_array(nums1, nums2)
print(result)






