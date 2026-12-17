# # # nums = [9, 7, 3, 5, 0, 4]
# # # print(sorted(nums, reverse=True))

# # # nums.reverse()
# # # print(nums)

# # # print(min(nums), max(nums), sum(nums), len(nums))

# # word = ["Fun", "is", "Python"]
# # # word.append("Programing")
# # # word.sort(key=len)
# # # print(word)

# # newWord = word.copy()
# # newWord.append("language")
# # print(newWord)

# person = {"name": "Rohan Shrestha", "age": 22, "city": "Kathmandu", "email": "rohanshrestha@gmail.com"}
# print(person.get("name"))
# print(person.get("email", "Not Found"))
# print("email" in person)
# person["Phone"] = 9810101010
# print(person.get("Phone"))
# print(len(person))

# print(person)

# del person["city"]
# print(person)

# remove_value = person.pop("age", None) # removes the key-value pair for "age" and returns the value, or None if the key doesn't exist
# print(remove_value)

#sets

nums = {1, 2, 2, 3, 3, 3}
print(nums)
print(set([1,2,2,3,3,3,3,4,5,5,6,6,7,8,9,9]))

empty = set()

nums.add(10)
nums.remove(3)
nums.discard(5) # removes 5 if it exists, does nothing if it doesn't
print(nums)