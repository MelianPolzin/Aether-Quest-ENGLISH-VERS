import random
nm = input("What is your first and last name?") # asks user for their name
classes = ["warrior", "mage", "archer", "rogue"]
print("Dear", nm)
import time
time.sleep(1)
print("Here are the available classes:", classes)
import time
time.sleep(1)
print("____________________________")
print("Welcome to AetherQuest")
print("____________________________")
print("")
import time
time.sleep(1)
print("There are", len(classes), "available classes.") # displays available classes
print("")
user = input("What is your player name: ")
print("")
import time
time.sleep(1)
print("Hello", user)
print("")
import time
time.sleep(1)
print("I will now ask you to choose a class from the", len(classes), "available ones.")
print("")
import time
time.sleep(1)
choix = input("Which one do you choose? ") # class selection
print("")
while choix not in classes:
    choix = input("Unknown class, please retype: ")

print("You have chosen the class:", choix)
print("")
import time
time.sleep(1)
print("I will now ask you to choose an element to remove from the list of classes.")
print("")
import time
time.sleep(2)
suppr = input("Which element do you want to remove? ")
print("")
while suppr not in classes:
    print("The class", suppr, "does not exist in the list.")
    suppr = input("Which element do you want to remove? ") 
classes.remove(suppr)
print("The class", suppr, "has been removed from the list.")
print("")
import time
time.sleep(1)
print("Here is the new list of classes:", classes)
print("")
inventaire = ["Dragon's chest keys", "Apple"] # inventory management 
import time
time.sleep(1)
print("Here is your inventory:", inventaire)
print("")
import time
time.sleep(1)
ajoutes = input("What do you want to add to your inventory?: ")
inventaire.append(ajoutes)
print("Here is your inventory after your addition:", inventaire)
print("")
import time
time.sleep(1)
comb = input("Do you want to challenge the Dragon? Yes or No?")
print("")
if comb == "Yes" or comb == "yes":
   print("Very well, brave young one")
else:
   print("You decide to do nothing, go back to sleep, goodbye")
   quit()
import time
time.sleep(1)
print("___________________________________________________")
print("       \(______     ______)/")
print("       /`.----.\   /.----.`\,")
print("      } /      :} {:      \ {")
print("     / {        } {        } \,")
print("     } }      ) } { (      { {")
print("    / {      /|\}!{/|\      } \,")
print("    } }     ( (.""^"".))     { {")
print("   / {       (d\   /b)       } \,")
print("   } }       |\~   ~/|       { {")
print("  / /        | )   ( |        \ \,")
print(" { {        _)(,   ,)(_        } }")
print("  } }      //  `" "`  \\      { {")
print(" / /      //     (     \\      \ \,")
print("{ {      {(     -=)     )}      } }")
print(" \ \      /)   -=(=-     (\    / /")
print("  `\\   /'/    /-=|\-\    \`\  //'")
print("    `\{  |   ( -===- )   |  }/'")
print("      `  _\   \-===-/   /_  '")
print("      ""  (_(_(_)'-=-'(_)_)_)")
print("_____________________________________________________")
import time
time.sleep(2)
print("DRAGON RIGHT AHEAD!!!")
print("")
import time
time.sleep(2)
print("He doesn't look very happy to see you-")
print("")
import time
time.sleep(2)
print("To fight, you will have to use your luck, as classes do not affect your combat ¯\_(ツ)_/")
print("")
import time
time.sleep(2)
print("Here is how it works: you will have two choices, and the dragon will or won't deal damage. You and the dragon both have 100 health. The game uses a random damage system")
print("")
vieh = 100
vied = 100
print("_________________________________________________________________________")
print("BEGINNING       OF       THE       FIGHT")
print("_________________________________________________________________________")
print("")
print("You go first!")
print("")
while vieh > 0 and vied > 0:
    choix = input("Your turn, do you choose 1 or 2? ")
    print("")

    # The dragon "chooses" a random number between 1 and 2
    hasard = random.randint(1, 2)

    print(f"The winning number was: {hasard}")
    print("")

    if int(choix) == hasard:
        degats = random.randint(10, 30)
        vied -= degats
        print(f"Well done! You deal {degats} damage to the dragon.")
        print("")
    else:
        degats = random.randint(5, 25)
        vieh -= degats
        print(f"Missed! The dragon deals {degats} damage to you.")
        print("")

    print(f"Your health: {vieh} | Dragon's health: {vied}")
    print("")
    print("--------------------------------------------------")
if  vieh <= 0:
    print("You lost, the dragon defeated you")
    print("GAME OVER (bad ending)")
    quit()
else :
   print("You defeated the dragon, well done!")
   print("")
   import time
   time.sleep(1)
   print("You won!")
   print("")
   import time
   time.sleep(1)
   buttin = ["gold", "silver", "copper", "iron", "sword", "armor", "healing potion", "strength potion"]
   print("Here is the dragon's loot:", buttin)
   print("")
   import time
   time.sleep(3)
   print("The loot is now added to your inventory!")
   inventaire.append(buttin)
   print("")
   import time
   time.sleep(2)
   print("Well done! You finished the game with the good ending!")

# For anyone reading this code, know that I am a beginner in Python, 
# I consider this code quite chaotic but it works at least. 
# I did my best and I always try to improve and learn more :)
# PS: The next personal step would be to transform it into a mini app 
# with an interface that I will draw myself. I still need to learn how to do that,
# but I will try to do it in the coming months during my Python learning and 
# potentially other programming languages.