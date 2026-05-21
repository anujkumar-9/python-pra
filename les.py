#1 print("hello rao")
# Write a program to print Twinkle twinkle little star poem in python.
# print('''Twinkle, twinkle, little star,
#        How I wonder what you are.
#        Up above the world so high,
#        Like a diamond in the sky.
#        Twinkle, twinkle, little star,
#        How I wonder what you are.
#        2. When the blazing sun is gone,
#        When he nothing shines upon,
#        Then you show your little light,
#        Twinkle, twinkle, all the night.
#        Twinkle, twinkle, little star,
#        How I wonder what''')

# 2 Use REPL and print the table of 5 using it.
# so i use REPL
# print('''>>> 5*1
# 5
# >>> 5*2
# 10
# >>> 5*3
# 15
# >>> 5*4
# 20
# >>> 5*5
# 25
# >>> 5*6
# 30
# >>> 5*7
# 35
# >>> 5*8
# 40
# >>> 5*9
# 45
# >>> 5*10
# 50''')



# Write a python program to print the contents of a directory using the os module.
import os

directory = "C:/Users/acer"

for item in os.listdir(directory):
    full_path = os.path.join(directory, item)
    print(full_path)
