#name the file as main.py , uncomment the imports and basic functions, complete the code by writing remainig functions

import re, random

from colorama import Fore, init

# # Initialize colorama (autoreset ensures each print resets after use)

init(autoreset=True)

# # Destination & joke data

destinations = {

"beaches": ["Bali", "Maldives", "Phuket"],

"mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas"],

"cities": ["Tokyo", "Paris", "New York"]

}

jokes = [

"Why don't programmers like nature? Too many bugs!",

"Why did the computer go to the doctor? Because it had a virus!",

"Why do travelers always feel warm? Because of all their hot spots!"

]

# # Helper function to normalize user input (remove extra spaces, make lowercase)

def normalize_input(text):

    return re.sub(r"\s+", " ", text.strip().lower())

# Provide travel recommendations (recursive if user rejects suggestions)
def recommend():
    print(Fore.CYAN+"Travelbot: BEACHES , CITIES , MOUNTAINS")
    preferrence=input(Fore.YELLOW+"you:")
    preferrence=normalize_input(preferrence)
    if preferrence in destinations:
        suggestion=random.choice(destinations[preferrence])
        print(Fore.GREEN + f"Travelbot how about you {suggestion}")
        print(Fore.CYAN+"Do you like it Yes/No")
        answer=input(Fore.YELLOW+"You").lower()
        if answer=="yes":
            print(Fore.GREEN+ "Awesome , Enjoy")
        elif answer=="no":
            print(Fore.RED+ "Let's try another")
            recommend()
        else:
            print(Fore.RED+ "Let's try another")
            recommend()
    else:
         print(Fore.RED+ "Sorry, I don't have that kind of destination")
    show_help()


# Offer packing tips based on user’s destination and duration
def packing_tips():
     print(Fore.CYAN+ " Travelbot: WHere to")
     location=normalize_input(input(Fore.YELLOW+"You:"))
     print(Fore.CYAN+ "Travelbot: How many days")
     days=input(Fore.YELLOW+"You:")
     print(Fore.GREEN+f"Travelbot:Packing tips for {days} days in {location}")
     print(Fore.GREEN+"pack versatile cloths")
     print(Fore.GREEN+"Bring chargers or adapters")
     print(Fore.GREEN+"Check weather forecast")
    

# Tell a random joke
def Tell_joke():
    print(Fore.YELLOW+f"Travelbot:{random.choice(jokes)}")


# Display help menu
def show_help():
    print(Fore.MAGENTA+"I can")
    print(Fore.GREEN+"Suggest travel spots(say reccomedtion)")
    print(Fore.GREEN+"Offer packing tips(say packing)")
    print(Fore.GREEN+"Tell a JOKE(saya joke)")
    print(Fore.CYAN+"Type exit or bye to end")

# Main chat loop
def chat():

    print(Fore.CYAN + "Hello! I'm TravelBot.")

    name = input(Fore.YELLOW + "Your name? ")

    print(Fore.GREEN + f"Nice to meet you, {name}!")

    show_help()

    while True:

        user_input = input(Fore.YELLOW + f" {name}: ")

        user_input = normalize_input(user_input)

        if "recommend" in user_input or "suggest" in user_input:

            recommend()

        elif "pack" in user_input or "packing" in user_input:

            packing_tips()

        elif "joke" in user_input or "funny" in user_input:

            Tell_joke()

        elif "help" in user_input:

            show_help()

        elif "exit" in user_input or "bye" in user_input:

            print(Fore.CYAN + "TravelBot: Safe travels! Goodbye!")

            break

        else:

            print(Fore.RED + "TravelBot: Could you rephrase?")

    # Run the chatbot

if __name__ == "__main__":

    chat()

    # Run the chatbot

    # if __name__ == "__main__":

    # chat()