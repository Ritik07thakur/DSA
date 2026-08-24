def findName(names , target):
    left = 0
    right = len(names)-1
    while left <= right:
        middle = (left + right)//2
        if names[middle]==target:
            return middle
        elif names[middle]<target:
            left = middle+1
        else:
            right = middle-1
    return -1

def findNumber(numbers , targetedNumber):
    left = 0
    right = len(numbers)-1
    middle = left + right//2
    while left <= right:
        if numbers[middle]==targetedNumber:
          return middle
        elif numbers[middle]<targetedNumber:
          left = middle +1
        else:
         right = middle-1
    return -1


names = [
    "ritik",
    "rahul",
    "rohit",
    "aman",
    "arjun",
    "karan",
    "vikas",
    "aditya",
    "sumit",
    "raj",
    "ankit",
    "ashish",
    "deepak",
    "mohit",
    "sahil",
    "varun",
    "nikhil",
    "vivek",
    "abhishek",
    "yash",
    "pranav",
    "harsh",
    "manish",
    "tushar",
    "ayush"
]

target = "manis"

result = findName(names, target)
if result != -1:
    print(f"Name found at index {result}")
else:
    print("Name not match")


