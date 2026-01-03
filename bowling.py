#bowling.py
#Bowling game score calculator
def get_roll_values(game):
    rolls=[]

    for ch in game:
        if ch=="X":
            rolls.append(10)     #strike

        elif ch=="-":
            rolls.append(0)   #miss

        elif ch=="/":
            spare_value=10-rolls[-1]
            rolls.append(spare_value)  #spare
        
        else:
            rolls.append(int(ch)) #0-9
            
            
            
            
    return rolls

def calculate_score(game):
    rolls=get_roll_values(game)
    score=0
    roll_index=0  
    for frame in range(10):
        #strike
        if rolls[roll_index] == 10:
             score += 10 + rolls[roll_index + 1] + rolls[roll_index + 2]  # 10 pins in first roll 
             roll_index+=1  # strike only has one roll 
        #spare 
        elif rolls[roll_index] + rolls[roll_index + 1] == 10:
            score += 10 + rolls[roll_index + 2]   # Two rolls add up to 10 +next roll bonus 
            roll_index += 2# spare uses two roll  
        #open frame 
        else :
            score += rolls[roll_index] + rolls[roll_index + 1]#sum of the two rolls 
            roll_index += 2
                
                
                
    return score


        

