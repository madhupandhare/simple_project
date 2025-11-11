from greetings import Greetings
name = input('What\'s your name?')
g = Greetings(name)
print(g.say_hi())