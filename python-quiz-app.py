print("WELCOME TO QUIZZ")
score=0
total_questions=3
print("\n Question 1: What is the capital of Pakistan?")
print("A:lahore")
print("B: islamabad")
print("C: karachi")

answer1=(input("Enter your answer(A/B/C): "))
answer1=answer1.upper()

if answer1=="B":
    print("Correct")
    score+=1
elif answer1 in ["A","C"]:
    print("wrong")
else:
    print("Invalid input")

#QUESTION 2
print("\n Question 2: What is the sum of 5+5?")
print("A.10")
print("B.15")
print("C.25")
answer2=(input("Enter your answer(A/B/C):"))
answer2=answer2.upper()

if answer2=="A":
    print("Correct")
    score+=1
elif answer2 in ["B","C"]:
    print("wrong")
else:
    print("Invalid input")


#QUESTION 3
print("\n Question 3: Which keyword is ues to take input in python?")
print("A:str")
print("B:int")
print("C:scan")
answer3=(input("Enter your answer(A/B/C):"))
answer3=answer3.upper()

if answer3=="B":
    print("Correct")
    score+=1
elif answer3 in ["A","C"]:
    print("wrong")
else:
    print("Invalid input")

print("QUIZZ IS FINISHED")
percentage=(score/total_questions)*100
print("your score is",score,"out of",total_questions)
print("Your percentage is",percentage,"%")
if percentage<=50:
    print("FAIL")
else:
    print("PASS")

print("Thank you for playing")
