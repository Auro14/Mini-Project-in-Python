print("Welcome to my Computer quiz!")
score  = 0

playing = input("Do you want to play ?   ")

if playing != "yes":
    quit() 

print("Okay! Let's play: ")

answer = input("What does CPU stand for ?")
if answer == "Central processing unit":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("Who is the father of modern computer ?")
if answer == "Charles Babbage":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("Who is the father of AI ?")
if answer == "Alan Turing":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("Who is the owner of Microsoft ?")
if answer == "Bill Gates":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

print("Yeaa !! you successfully completed the quize")

print("your score out of 4 is : ",score)