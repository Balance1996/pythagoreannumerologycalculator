

numerical_rep={1:["a","j","s"],
               2:["b","k","t"],
               3:["c","l","u"],
               4:["d","m","v"],
               5:["e","n","w"],
               6:["f","o","x"],
               7:["g","p","y"],
               8:["h","q","z"],
               9:["i","r"]
               }
maxdate_month={
               1:31,
               2:28,
               3:31,
               4:30,
               5:31,
               6:30,
               7:31,
               8:31,
               9:30,
               10:31,
               11:30,
               12:31
               }
def decode_alpha(fullname_input):
    for rep,dic_li in numerical_rep.items():
        if fullname_input in dic_li:
            return rep
    print("No such alphabet.")
    return None
def is_leap_year(year_input):
   if year_input%400==0 and year_input%100==0:
       return True
   elif not year_input%400==0 and year_input%100==0:
       return False
   
   elif year_input%4==0:
       return True
   else:
       return False
def eval_aspect(fullname_input, day_input, month_input, year_input):
    
    if not fullname_input.replace(" ","").isalpha():
        print("No such name.")
        return None
    
    if not day_input.replace(" ","").isdigit():
        print("No such number")
        return None
    
    if not month_input.replace(" ","").isdigit():
        print("No such number")
        return None
    
    if not year_input.replace(" ","").isdigit():
        print("No such number")
        return None
   
    if not 1<=int(month_input)<=12:
        return None
    
    selected_max_mnum=None
    day_input=int(day_input)
    month_input=int(month_input)
    year_input=int(year_input)
    for month_num,max_mnum in maxdate_month.items():
        if int(month_input)== month_num:
            selected_max_mnum=max_mnum
            break
    if month_input==2:
        #print("February month")
        is_feb_leapyear=is_leap_year(year_input)
        if is_feb_leapyear:
            selected_max_mnum=29
          
            
        else:
            selected_max_mnum=28
            
    
    if not 1<=day_input<=selected_max_mnum:
        print("Invalid day")
        return None
    return True
def get_lifepath(day_input, month_input, year_input):
    sum_lifepath=day_input+month_input+year_input
    return reduce_number(sum_lifepath)
   
def reduce_number(number):
    while True:
        if number not in [11,22,33] and number>9:
            number=sum(int(d) for d in str(number))
            
        else:
            return number
def get_soulurge(fullname_input):
    total=0
    for letter in fullname_input:
        if letter in "aeiou" and letter.isalpha():
            get_vowel=decode_alpha(letter)
            total+=get_vowel
    return reduce_number(total)
                
def get_personality(fullname_input):
    total=0
    for letter in fullname_input:
        if letter not in "aeiou" and letter.isalpha():
            get_consonant=decode_alpha(letter)
            total+=get_consonant
    return reduce_number(total)
    
def get_destiny(fullname_input):
    total=0
    for alpha in fullname_input:
        if alpha.isalpha():
            full_decode=decode_alpha(alpha)
            total+=full_decode
    return reduce_number(total)
        
  
        
    
    
    
        
    
    
        
    

   
    
   
    
    
    
    
 
        