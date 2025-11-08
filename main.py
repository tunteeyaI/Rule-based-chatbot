import re, random #analyze the user input
from colorama import Fore,Style, init #for colorama text output and input
#initialize colorama
init(autoreset=True)
#store destinations
destination={
    "cities": ["Accra", "Kumasi", "Atlanta", "Rio de Jenerio"],
    "countries": ["USA", "Brazil", "Australia", "Carlifonia", "Maxico", "Spain"],
    "stores": ["Wallmart", "Gucci", "Melcom","IKEA"]
}
#clean the user input
def cleaninput(text):
    return re.sub(r"\s+", ",",text.strip().lower())
#suggest a destination based on what the user wants
def recommend():
    #welcome message
    print(Fore.GREEN+"TravelBot:Cities, Countries or Stores? Where do you want to be?")
    userinput=input(Fore.CYAN+"You: ")
    #clean the input
    userinput=cleaninput(userinput)
    if userinput in destination:
        #make a suggestion
        suggestion=random.choice(destination[userinput])
        print(Fore.LIGHTBLUE_EX+f"TravelBot: I suggest you try out {suggestion}!")
        print(Fore.LIGHTBLUE_EX+"TravelBot:Do you like it? (yes/no)")
        answer=input(Fore.LIGHTYELLOW_EX+"You: ").lower()
        if answer=="yes":
            print(Fore.LIGHTRED_EX+"TravelBot: Great choice. Have an excellent vacation!")
        elif answer=="no":
            print(Fore.LIGHTMAGENTA_EX+"TravelBot: No problem! Let's try again. ")
            recommend()
        else:
            print(Fore.BLACK+"TravelBot: Sorry! I didn't understand that. Let's try again")
            recommend()
    else:
        print(Fore.LIGHTRED_EX+"TravelBot: Sorry, I can only suggest cities, countries or stores. Let's try again.")
#start the recommendation process
if __name__=="__main__":
    recommend()