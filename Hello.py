""""
born_year=input("What year were u born?")
age=2026 - int(born_year)
print(f"u are {age} this year.")

"""

"""
age checker
age= int(input("What's ur age?"))
if age < 13 :
    print("u are a child.")
elif age <= 17 :
    print("u are a teenager.")
elif age <= 59 :
    print("u are an adult.")
else:
    print("u are a senior.")
"""

"""
UNIVERSITY ADMISSION CHECKER
age=int(input("What's ur age?"))
score=int(input("What's ur merit?"))
if age >= 18 and score >= 80 :
    print("u are eligible for admission.")
else:
    print("u are not eligible for admission")
"""

"""
DISCOUNT ELIGIBILITY
age=int(input("What's ur age?"))
student=input("Are u a student?").lower()
if age <= 18 or student == "yes" :
    print("u are eligible for the discont.")
else:
    print("u are not eligible for the discount.")
"""

"""
COUNTDOWN
count=int(input("Countdown start from?"))
while count > 0 :
    print(count)
    count -= 1
else: 
    print("Blast off!")
"""

"""
guess = int(input("Guess the number:"))
while guess != 7 :
    if guess > 7:
        print("too high!")
    elif guess < 7:
        print("too low!")
    guess= int(input("Guess the number:"))
print("u got it!")
"""

"""
total=0
for number in range (1,6):
    total += number

print(f"the sum is {total}")
"""

"""
MULTIPLICATION TABLE
number_multiplied=int(input("Number for multiplication:"))
for number in range(1,13):
    print(f"{number} times {number_multiplied}={number * number_multiplied}")
"""

"""
FACTORIAL
number=int(input("Number:"))
result=1
for numbers in range(1,number+1):
    result*=numbers
print(result)
"""

"""
games=["lol", "valorant", "hok", "coc"]
fav_game=input("whats your favourite game?").lower()
if fav_game in games:
    print("Yes! Ur fav game is in the list.")
else:
    print("NO! Ur fav game is not in the list.")
"""
"""
GAMES LIST
games=["lol","valorant","hok"]
fav_game=input("What's ur favourite game?")
games.append(fav_game)
print("Games in the list:")
for game in games:
    print(game)
"""

"""
games=["valorant","hok","mc"]
game_added=input("What game u want to add in ur fav list?")
games.append(game_added)
num_games=int(len(games))
print(f"Now u have {num_games} games in ur list")
"""

"""
Average score calculator
scores = [80, 95, 72, 88, 91]
num_score=len(scores)
total_score=0
for score in scores:
    total_score += score
print (f"The average score is {total_score / num_score}")
"""

"""
scores = [80, 95, 72, 88, 91]
lowest = scores[0]
for score in scores:
    if score < lowest:
        lowest = score
print(lowest)
"""

"""
scores = [80, 95, 72, 88, 91]
total=0
num_scores=len(scores)
for score in scores:
    total+=score
average=total/num_scores

count=0
for score in scores:
    if score > average:
        count+=1
print(f"Average score:{average}")
print(f"Number of score above average:{count}")
"""

"""
def show_game(games):
    for game in games:
        print(game)

fav_games=["lol","vlr","mc"]
show_game(fav_games)
"""

"""
def game_intro(game,type):
    print(f"{game}is a {type} game.")

game_intro("Valorant","fps")
"""

"""
def average_score(a,b):
    return a/b
    
scores = [80, 95, 72, 88, 91]
total = 0
for score in scores:
    total += score
len_score=len(scores)

average= average_score(total,len_score)
print(average)
"""

"""
FUNCTION
def calculated_average(scores):
    total=0
    num=len(scores)
    for score in scores:
        total+= score
    average=total/num
    return average


def check_pass(score):
    if score >50 :
        return "pass"
    else:
        return "failed"

marks=[70,40,25,97,10]
result=calculated_average(marks)
check=check_pass(result)
print(f"Average marks: {result}")
print(f"Result: {check}")
"""

games=[{
    "name":"Valorant",
    "type":"fps"
},
{
    "name":"HOK",
    "type":"moba"
},
{
    "name":"Soul knight",
    "type":"ROG"
}]

for game in games:
    print(game["name"])