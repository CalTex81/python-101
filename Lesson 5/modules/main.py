import hi
import bye

name = input("What is your name? ")
status = input("Are you arriving or leaving? (A/L): ").upper()

if status == "A":
    print(hi.say_hi(name))
elif status == "L":
    print(bye.say_bye(name))