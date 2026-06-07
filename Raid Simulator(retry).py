#Raid Simulator
damageaxe = 75
damagesword = 50
user_turn = 0
boss_turn = 0
boss_health = 500
user_health = 250
choice = input("Choose your weapon: Axe or Sword? ")
if choice == "Axe":
    print("You have chosen the axe!")
elif choice == "Sword":
    print("You have chosen the sword!")
else:
    print("Invalid choice, defaulting to sword.")
    choice = "Sword"

while boss_health > 0 and user_health > 0:
    if choice == "Axe":
        print("You swing your axe at the boss!")
        boss_health -= damageaxe
    else:
        print("You swing your sword at the boss!")
        boss_health -= damagesword
    if boss_health < 0:
        boss_health = 0
    print(f"The boss has {boss_health} health left.")
    user_turn += 1

    if boss_health <= 0:
        break

    print("The boss attacks you!")
    user_health -= 30
    if user_health < 0:
        user_health = 0
    print(f"You have {user_health} health left.")
    boss_turn += 1

if boss_health <= 0:
    print(f"Congratulations! You have defeated the boss in {user_turn} turns!")
elif user_health <= 0:
    print(f"You were defeated by the boss in {boss_turn} turns. Better luck next time!")
