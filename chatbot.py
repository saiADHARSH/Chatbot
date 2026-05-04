import re , random
from colorama import Fore, init
init(autoreset=True)

destination = {
    "mountains" = ["Mount Fuji , Mount Everest , Mount Kailash"]
    "beaches" = [" Paradise Beach , Marina beach , Rock Beach"]
    "cities" = ["Tokyo , Arizona , Delhi"]
}

jokes = [
    "Why don't proggrammers like nature? Too many bugs!"
    "Why did the computers go to the hospital? Cuz they hada a virus!"
    " Why did the travellers feel warm and get internet ? Cuz they went to their hot spots "
]

def normalize_input(text):
    return re.sub(r"\s+", " ", text.strip().lower())

def recommend():
    print(Fore.CYAN + "TravelBot: Beaches, mountains, or cities?")
    preference = input(Fore.YELLOW + "You: ")
    preference = normalize_input(preference)

    if preference in destinations:
        suggestion = random.choice(destinations[preference])
        print(Fore.GREEN + f"TravelBot: How about {suggestion}?")
        print(Fore.CYAN + "TravelBot: Do you like it? (yes/no)")
        answer = input(Fore.YELLOW + "You: ").lower()

        if answer == "yes":
            print(Fore.GREEN + f"TravelBot: Awesome! Enjoy {suggestion}!")
        elif answer == "no":
            print(Fore.RED + "TravelBot: Let's try another.")
            recommend()

            else:    print(Fore.RED + "TravelBot: I'll suggest again.")    recommend()else:    print(Fore.RED + "TravelBot: Sorry, I don't have that type of destination.")    recommend()
