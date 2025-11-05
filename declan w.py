# connets --> use hashtags

# Varlables (Underscore Method)

My_name = "Declan"

fav_food = "pizza"

fav_corlor = "blue"

fav_hero ="Mr. Fantastic"

fav_number = "one"

#--------------------------------------------------------------------------------------------------
#math
num1 = 84765
num2 = 37644
num3 = 74769
num4 = 47658
num5 = 63744
num6 = 43535
num7 = 53445
num8 = 76864
num9 = 67676
num10 = 53647
num11 = 17274
num12 = 32783
result = num1 + num1
result = num1 + num2
result = num1 + num3
result = num1 + num4
result = num1 + num5
result = num1 + num6
result = num1 + num7
result = num1 + num8
result = num1 + num9
result = num1 + num10
result = num1 + num11
result = num1 + num12
result = num2 + num1
result = num2 + num2
result = num2 + num3
result = num2 + num4
result = num2 + num5
result = num2 + num6
result = num2 + num7
result = num2 + num8
result = num2 + num9
result = num2 + num10
result = num2 + num11
result = num2 + num12


#---------------------------------------------------------------------------------
import random

num = random.randint (1, 1-1000)
flag = True
guess = 0

print('Guess my number 1-1000: ', end = '')

while flag == True:
    guess = input()
    if not guess.isdigit():
        print('Invalid! Enter only digits 1-1000')
        break
    elif int(guess) < num :
        print('Too low, try again : ' , end = '')
    elif int(guess) > num :
        print('Too high, try again : ' , end = '')
    else:
        print('Correct... My number is ' + guess)
        flag = False
        
        
#Must Run Code To Try Out Game!