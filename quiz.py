print("welcome to my computer quiz")
pla = input( "do you want to play? ")

if pla.lower() != "yas":
   quit()
score = 0 
print("ok! let,s play : ")
ans = input(" what dose cpu stand for ?")
if ans == "central processing unit":
    print ('correct')
    score +=1
    score = score + 1
else:
    print( 'incorrect')
    
ans = input(" waht dose GPU stand for?")
if ans == " graphics processing unit":
    print ('correct')
    score +=1
else:
    print( 'incorrect')
    
ans = input(" what dose RAM stand for ?")
if ans == "random access memory":
    print ('correct')
    score +=1
else:
    print( 'incorrect')
    
ans = input(" what dose PSU stand for ?")
if ans == "power supply":
    print ('correct')
    score +=1
else:
    print( 'incorrect')
print("you got "  + str(score) +  ' questions corret')
    

