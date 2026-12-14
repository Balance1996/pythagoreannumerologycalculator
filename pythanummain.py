from pythanumfunction import (
    eval_aspect,
    reduce_number,
    decode_alpha,
    get_lifepath,
    get_soulurge,
    get_personality,
    get_destiny
)

def main():
    
    not_processing=True
    while not_processing:
        fullname_input=input("Enter your name:\n").lower()
        day_input= input("Enter the day of birth:\n")
        month_input=input("Enter the month of birth:\n")
        year_input=input("Enter the year of birth:\n")
        get_eval=eval_aspect(fullname_input, day_input, month_input, year_input)
        if get_eval is None:
            continue
        else:
            not_processing=False
            day_input=int(day_input)
            month_input=int(month_input)
            year_input=int(year_input)
            to_soulurge=get_soulurge(fullname_input)
            to_personality=get_personality(fullname_input)
            to_destiny=get_destiny(fullname_input)
            to_lifepath=get_lifepath(day_input, month_input, year_input)
            print("Life Path:", to_lifepath)
            print("Soul Urge:", to_soulurge)
            print("Personality:", to_personality)
            print("Destiny:", to_destiny)

if __name__ == "__main__":
    main()
    