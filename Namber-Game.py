import random
t = input ("type a number:")

if t.isdigit():
    t = int(t)
    if t <= 0:
       print('please type a number large than 0 next time')
       quit() 
else:
    print('please type a number next time')
    quit()
    
random_n = random.randint(0,t)
guesses = 0
print(random_n)
while  True :
    
    guesses += 1
    u = input ("make a guess")
    if u.isdigit():
     u= int(u)
    if u <= 0:
       print('ooooooooo')
    
    else:
        print('please type a number next time')
        continue
     
    if u == random_n:
        print("you got it !")
        break
    else:
        if u > random_n:
            print("you were above the number!")
        else:
            print("you were below the number ")
            
print("you got it in", guesses, "guesses")
