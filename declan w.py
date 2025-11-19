# connets --> use hashtags

# Varlables (Underscore Method)

My_name = "Declan"

fav_food = "pizza"

fav_corlor = "blue"

fav_hero ="Mr. Fantastic"

fav_number = "one"

#--------------------------------------------------------------------------------------------------
#math
num1 = 1
num2 = 2
num3 = 3
num4 = 4
num5 = 5
num6 = 6
num7 = 7
num8 = 8
num9 = 9
num10 = 10
num11 = 11
num12 = 12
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
result = num3 + num1
result = num3 + num2
result = num3 + num3
result = num3 + num4
result = num3 + num5
result = num3 + num6
result = num3 + num7
result = num3 + num8
result = num3 + num9
result = num3 + num10
result = num3 + num11
result = num3 + num12
result = num4 + num1
result = num4 + num2
result = num4 + num3
result = num4 + num4
result = num4 + num5
result = num4 + num6
result = num4 + num7
result = num4 + num8
result = num4 + num9
result = num4 + num10
result = num4 + num11
result = num4 + num12
result = num5 + num1
result = num5 + num2
result = num5 + num3
result = num5 + num4
result = num5 + num5
result = num5 + num6
result = num5 + num7
result = num5 + num8
result = num5 + num9
result = num5 + num10
result = num5 + num11
result = num5 + num12
result = num6 + num1
result = num6 + num2
result = num6 + num3
result = num6 + num4
result = num6 + num5
result = num6 + num6
result = num6 + num7
result = num6 + num8
result = num6 + num9
result = num6 + num10
result = num6 + num11
result = num6 + num12
result = num7 + num1
result = num7 + num2
result = num7 + num3
result = num7 + num4
result = num7 + num5
result = num7 + num6
result = num7 + num7
result = num7 + num8
result = num7 + num9
result = num7 + num10
result = num7 + num11
result = num7 + num12
result = num8 + num1
result = num8 + num2
result = num8 + num3
result = num8 + num4
result = num8 + num5
result = num8 + num6
result = num8 + num7
result = num8 + num8
result = num8 + num9
result = num8 + num10
result = num8 + num11
result = num8 + num12
result = num9 + num1
result = num9 + num2
result = num9 + num3
result = num9 + num4
result = num9 + num5
result = num9 + num6
result = num9 + num7
result = num9 + num8
result = num9 + num9
result = num9 + num10
result = num9 + num11
result = num9 + num12
result = num10 + num1
result = num10 + num2
result = num10 + num3
result = num10 + num4
result = num10 + num5
result = num10 + num6
result = num10 + num7
result = num10 + num8
result = num10 + num9
result = num10 + num10
result = num10 + num11
result = num10 + num12
result = num11 + num1
result = num11 + num2
result = num11 + num3
result = num11 + num4
result = num11 + num5
result = num11 + num6
result = num11 + num7
result = num11 + num8
result = num11 + num9
result = num11 + num10
result = num11 + num11
result = num11 + num12
result = num12 + num1
result = num12 + num2
result = num12 + num3
result = num12 + num4
result = num12 + num5
result = num12 + num6
result = num12 + num7
result = num12 + num8
result = num12 + num9
result = num12 + num10
result = num12 + num11
result = num12 + num12

#----------------------------------------------------------------------------------------------------------------------------------

import random

# Card values and suits
suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
values = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
value_dict = {str(i): i for i in range(2, 11)}
value_dict.update({'J': 11, 'Q': 12, 'K': 13, 'A': 14})

# Create and shuffle deck
deck = [{'value': val, 'suit': suit} for suit in suits for val in values]
random.shuffle(deck)

# Split deck
player1 = deck[:26]
player2 = deck[26:]

round_count = 0
while player1 and player2:
    round_count += 1
    card1 = player1.pop(0)
    card2 = player2.pop(0)

    print(f"Round {round_count}:")
    print(f"  Player 1 plays {card1['value']} of {card1['suit']}")
    print(f"  Player 2 plays {card2['value']} of {card2['suit']}")

    if value_dict[card1['value']] > value_dict[card2['value']]:
        print("  Player 1 wins the round!\n")
        player1.extend([card1, card2])
    elif value_dict[card1['value']] < value_dict[card2['value']]:
        print("  Player 2 wins the round!\n")
        player2.extend([card1, card2])
    else:
        print("  It's a tie! Each player keeps their card.\n")
        player1.append(card1)
        player2.append(card2)

if len(player1) > 0:
    print("Player 1 wins the game!")
else:
    print("Player 2 wins the game!")