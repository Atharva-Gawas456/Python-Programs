# class Node:
#     def __init__(self, init__data):
#         self.data = init__data
#         self.next = None
#         pass
#     def get_data(self):
#         return self.data
#     def get_next(self):
#         return self.next
#     def set_data(self, new_data):
#         self.data = new_data
#     def set_next(self, new_next):
#         self.next = new_next

# temp = Node(89)
# temp.get_data()

# class UnorderedList:
#     def __init__(self):
#         self.head = None
#         pass
#     def is_empty(self):
#         return self.data == None
#     def add(self,item):
#         temp = Node(item)
#         temp.set_next(self.head)
#         self.head = temp
#     def size(self):
#         current = self.head
#         count = 0
#         while current != None:
#             count = count + 1
#             current.get_next()
#         return count

# my_list = UnorderedList()
# my_list.add(23)
# my_list.add(56)
# my_list.add(12)
# my_list.add(10)
# my_list.add(25)
# my_list.add(14)

# my_list.size()


# n = input(str("Enter a word: "))
# word = []
# if (len(n)>100):
#     print("Invaild Word")
# else:
#     if (len(n) > 10):
#         word = n.split()
#         print(word[0], len(word) - 2, word[-1])
    

# def abbreviate_word(word):
    
#     return word

# n = int(input("Enter the number of words: "))
# words = []

# for _ in range(n):
#     word = input()
#     if len(word) > 100:
#         print("Invalid Word")
#     elif len(word) >= 10:
#         word = (f"{word[0]}{len(word) - 2}{word[-1]}")
#         words.append(word)
#     else:
#         words.append(word)

# print(words)


# Function to abbreviate a word if it's too long
# def abbreviate_word(word):
#     if len(word) > 10:
#         return f"{word[0]}{len(word) - 2}{word[-1]}"
#     return word

# # Read the number of words
# n = int(input("Enter the number of words: "))
# words = []

# # Read each word and store it in the list
# for _ in range(n):
#     word = input()
#     if len(word) > 100:
#         print("Invalid Word")
#         continue
#     words.append(word)

# # Process each word and print the result
# for word in words:
#     print(abbreviate_word(word))


# w = int(input())

# if(w % 2 == 0 and w > 0 and w != 2 and w <= 100):
#     print("YES")
# elif(w > 100):
#     print("Invalid weight")
# else:
#     print("NO")

# n = int(input())

# for i in range(0, 3):
#     arr = []
#     num = input()
#     if (num != 0 or num != 1):
#         print("Invalid Num")
#     else:
#         arr.append(num)


# sum_int = input()
# # sum_int = int(sum)
# arr = []
# num = []
# num = sum_int.split()
# arr.append(num)


# for i in len(sum_int):
#     if sum_int[i] != '+':
#         arr.append(sum_int[i])
#         i += 1

# print(arr)


# n = input()
# num = n.split()
# for i in range(len(n)):
#     for j in range(len(n)):
#         i = 0
#         j = 0
#         if(num[i] != 4 and num[j] != 7):
#             print("NO")
#         else:
#             print("YES")

# s = input()
# summands = s.split("+")
# print(summands)
# # print(len(summands))

# n = int(input())
# rooms = 0
# for _ in range(n):
#     p, q = map(int, input().split())

#     if q < p:
#         print("Invaild")
#     else:
#         if q - p >= 2:
#             rooms += 1
# print(rooms)

# strs = ["flower","flow","flight"]

# for s in strs:
#     i = 0
# baskets = []
# fruits = []
# n = len(baskets)

# is_basket_used = [False] * n
# unplaced = 0

# for fruit_quantity in fruits:
#     placed = True
# for i in range(n):
#     if not is_basket_used[i] and baskets[i] >= fruit_quantity:
#         is_basket_used = True
#         placed = True

# if not placed:
#     unplaced += 1

# class Solution {
# public:
#     int numOfUnplacedFruits(vector<int>& fruits, vector<int>& baskets) {
#         for (int i=0;i<fruits.size();i++){
#             for (int j=0;j<baskets.size();j++){
#                 if (fruits[i]<=baskets[j]){baskets[j]=0;break;}
#             }
#         }
#         int ans=0;
#         for (int i=0;i<baskets.size();i++){if (baskets[i]!=0){ans++;}}
#         return ans;
#     }
# };


# arr = [1, 1, 2]
# n1 = len(arr)
# set_a = set(arr)
# n2 = len(set_a)
# list_a = list(set_a)
# n = n1 - n2

# for _ in range(n):
#     list_a.append('_')
# print(n2)
# print(n1)
# print(set_a)
# print(list_a)

# for i in range(len(arr)-1):
#     element = arr[0]
#     i = 0
#     if arr[i] 
# n = 10
# res = []
# for i in range(2, int(n**0.5) + 1):
#     if n % i == 0:
#         for num in range(2, n + 1):
#             res.append(num)
# print(res)

# s = "   fly me   to   the moon  "
# words = s.split(" ")
# n = len(words)
# for i in range(n):
#     i=0
#     for word in words:
#         if word[i] == '':
#             words.pop(i)
# print(words)
# print(type(words))

# digits = [9]
# n = digits[-1]
# s = n + 1
# digits.pop(-1)
# if s >= 10:
#     arr = [int(d) for d in str(s)]
#     print(arr)
# else:
#     digits.append(s)
#     print(digits)

# arr = [1, 1, 2, 3, 4, 5]
# val = int(input())

# n = len(arr)
# for i in range(n):
#     if arr[i] == val:
#         del arr[i]
#         arr.append('_')
#     i += 1

# print(arr)


# n = int(input())

# # if n < 0:
# #     n2 = n*(-1)
# #     str_n2 = str(n2)
# #     rev_str = str_n2[::-1]
# #     n2_int = int(rev_str)
# #     n2_f = n2_int*(-1)

# # print(n2_f)
# str_n = str(n)
# rev_str = str_n[::-1]
# n1 = int(rev_str)

# print(n)
# print(str_n)
# print(rev_str)
# print(n1)

# keypad = {
#     '2' : ["a", "b", "c"],
#     '3' : ["d", "e", "f"],
#     '4' : ["g", "h", "i"],
#     '5' : ["j", "k", "l"],
#     '6' : ["m", "n", "o"],
#     '7' : ["p", "q", "r", "s"],
#     '8' : ["t", "u", "w"],
#     '9' : ["x", "y", "z"]
# }
# print(keypad['2'])

# n = "23"
# arr = []
# for i in range(len(n)):
#     arr.append(n[i])

# print(arr)
# for i in range(len(arr)):
#     if arr[i] in keypad:
#         m = keypad[arr[i]]

# s = "WUBWEWUBAREWUBWUBTHEWUBCHAMPIONSWUBMYWUBFRIENDWUB"
# string = s.split("WUB")
# print(string)
# n = len(string)
# print(n)
# cleaned_list = [item for item in string if item != '']
# print(cleaned_list)
# # if string[0] == '' and string[n-1] =='':
# #     string.pop(0)
# #     string.pop(n-1)
# string2 = ' '.join(cleaned_list)


# n = input().split()
# length_n = len(n)
# set_n = set(n)
# length_set = len(set_n)
# print(type(n))
# print(n)
# print(set_n)
# print(length_n-length_set)

# n = int(input())
# p = input().split()
# q = input().split()
# s = set(p) | set(q)
# s.remove('0')
# if (len(s) == n):
#     print("I become the guy.")
# else:
#     print("Oh, my keyboard!")
# print(s)

# s = input()
# s_new = s.capitalize()
# s_final = s_new[0] + s[1:]
# print(s_final)

# n = 7
# s = n // 2
# print(s)

# a="parth'98,"
# b=""
# if a.isalnum():
#     for i in range(len(a)):
#         i = 0
#         b = b + a[i]
#         i += 1
# print(b)

# a = "atharva"
# print(set(a[0:2]))
# print(set(a))

s = "66555321"
# n = len(s)
# for i in range(0, n-1):
#     if len(set(s[i:i+3])) == 1:
#         print(s[i:i+3])
# arr = ['222','000', '111', '333', '444', '555', '666', '777', '888', '999']
# for i in range(0, len(arr) - 1):
#     if arr[i] in s:
#         print(arr[i])
# nums = [-1,0,1,2,-1,-4]
# result = []
# for i in range(0, len(nums)):
#     for j in range(1, len(nums)):
#         for k in range(2, len(nums)):
#             if (nums[i] + nums[j] + nums[k] == 0):
#                 result.append([nums[i], nums[j], nums[k]].sort())
# print(result)

# n, k = map(int, input().split())
# odd_count = (n + 1) // 2
# if k <= odd_count:
#     print(2 * k - 1)
# else:
#     even_position = k - odd_count
#     print(2 * even_position)

# n = int(input())
# sum_x = 0
# sum_y = 0
# sum_z = 0
# for _ in range(n):
#     x, y, z = map(int, input().split())
#     sum_x += x
#     sum_y += y
#     sum_z += z

# if sum_x == 0 and sum_y == 0 and sum_z == 0:
#     print("YES")
# else:
#     print("NO")

# parentheses = {
#     '(':')',
#     '{':'}',
#     '[':']'
# }
# print(parentheses[])

# n = int(input())
# arr = input().split()
# result = []
# for i in range(1,len(arr)):
#     if arr[i] < arr[i + 1]:
#         result.append(arr[i])
# # print(type(arr))
# print(result)
# num = 9666
# str_num = str(num)
# number = str_num.find('6')
# l = len(str_num) - 1
# new_num = num + 3 * (10**(l - number))
# print(new_num)

# nums = [1,1,2] 
# print(len(set(nums)))

print(15^-1 % 7)