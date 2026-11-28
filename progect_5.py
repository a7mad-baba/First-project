sknd=int(input("Please enter the number of seconds:\n"))

if sknd< 0 :
    
    print("--- Are you stupid? How do you expect me to represent tim using negativ numbers????? ---")

elif sknd == 0 :

    print("--- Think it through with a brain, if you actually possess one. ---")


else :

    #Calculate
    ment=sknd//60
    sec=sknd%60
    men = ment%60
    her=ment//60
    day=her//24
    her_1=her%24
    month=day//30
    day_1= day%30
    year = month//12
    month_1 = month%12

#print
    print(f"--- {year} aam, {month_1} month, {day_1} day, {her_1} H, {men} Men, {sec} S ---")