"""class Dog:
    species = "Canis familiaris"

    def __init__(self,name,age):
        self.name = name
        self.age = age

miles = Dog("Miles",4)
buddy = Dog("Buddy",9)
print(miles.name)"""


"""class Dog:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def description(self):
        return f"{self.name} is {self.age} years old"
    def speak(self,sound):
        return f"{self.name} says {sound}"
miles = Dog("MIles", 4)
print(miles.description())
print(miles.speak("Woof Woof"))"""

class Player:
    def __init__(self, name, number):
        self.name = name
        self.number = number

class Team:
    def __init__(self,name, players):
        self.name = name
        self.players = players

    def roster(self):
        player_list = []
        for player in self.players:
            player_list.append(player.name)
        return player_list

p1 = Player("Alice", 7)
p2 = Player("Bob", 10)
team = Team("Eagles", [p1, p2])


"""class Person:
    def __init__(self, name):
        self.name = name
    def greet(self, your_name):
        return "Hello %s, my name is %s" % (your_name, self.name)"""