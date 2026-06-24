"""def descending_order(num):
    lst = []
    for d in str(num):
        lst.append(int(d))
        lst.reverse()
    return lst
print(descending_order(51))"""

"""def reverse_words(text):
    lst = text.split()
    for i in range(len(lst)):
        lst[i] = lst[i][::-1]
    for j in range(len(lst)-1):
        lst[j] = lst[j]+" "
    return " ".join(lst)

print(reverse_words('This is an example!'))"""

import math


"""def fizzbuzz_plusplus(nums, words):
    multiply = math.prod(nums) # перемножаем все в списке что бы узнать до какого числа дойти
    answer = [] # пустой список для овтета
    for i in range(1, multiply + 1): # 1 потому что с 1 начинаем а +1 потому что range не дойдет до конца
        result = "" # собираем все слова сюда
        for j in range(len(nums)): # проходимся по списку цифр деля числа и сохраняя слова под таким же индексом
            if i % nums[j] == 0:
                result += words[j]
        if result == "": # не подходящие числа по условию задания добавляются
            result = i
        answer.append(result) # добавляем в список число или слово
    return answer"""

"""def spin_words(sentence):
    lst = sentence.split()
    answer = ""
    for i in range(len(lst)):
        if len(lst[i]) >= 5:
            answer = "".join(reversed(lst[i]))
        else:
            answer = "".join(lst[i])
    return lst """

"""class Person:
    def __init__(self, name):
        self.name = name
    def greet(self, your_name):
        return "Hello %s, my name is %s" % (your_name, self.name)"""

