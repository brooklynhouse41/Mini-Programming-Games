import random
import time

print("🎃 Welcome to the HAUNTED DOOR ADVENTURE!")
print("Three eerie doors stand before you each round...")
print("Behind them could be candy, curses, or creatures of the night...\n")

health = 100
candy = 0
round_num = 1

while health > 0:
    print(f"\n🕯️ Round {round_num}")
    print(f"💀 Health: {health} | 🍬 Candy: {candy}")
    print("Choose a door: [1], [2], or [3]")
    choice = input("> ")

    if choice not in ["1", "2", "3"]:
        print("👻 That’s not a real door, silly ghost.")
        continue

    print("You push open the creaky door...")
    time.sleep(1.5)

    outcome = random.choice([
        "treat", "trick", "monster", "ghost", "potion", "empty", "curse", "mystery"
    ])

    if outcome == "treat":
        sweets = random.randint(10, 40)
        candy += sweets
        print(f"🍭 Sweet! You found {sweets} pieces of candy!")

    elif outcome == "trick":
        damage = random.randint(10, 30)
        health -= damage
        print(f"😈 Trick! A jack-o'-lantern explodes and you lose {damage} health!")

    elif outcome == "monster":
        print("🧛 A vampire leaps out from the shadows!")
        fight = input("Do you FIGHT or RUN? > ").lower()
        if fight == "fight":
            if random.random() < 0.5:
                gain = random.randint(15, 30)
                candy += gain
                print(f"⚔️ You slay the vampire and collect {gain} candy from his cloak!")
            else:
                loss = random.randint(15, 25)
                print(f"🩸 The vampire bites you! You lose {loss} health!")
                health -= loss
        else:
            print("💨 You escape into the next hallway, heart pounding!")
            health -= 5

    elif outcome == "ghost":
        print("👻 A ghost floats toward you whispering your name...")
        time.sleep(1)
        event = random.choice(["friendly", "spooky"])
        if event == "friendly":
            heal = random.randint(10, 25)
            health = min(100, health + heal)
            print(f"The ghost blesses you. You regain {heal} health! ✨")
        else:
            drain = random.randint(10, 25)
            health -= drain
            print(f"The ghost drains your energy... you lose {drain} health! 💀")

    elif outcome == "potion":
        potion_type = random.choice(["healing", "cursed", "mystery"])
        if potion_type == "healing":
            heal = random.randint(15, 35)
            health = min(100, health + heal)
            print(f"🧪 You drink a healing potion and feel stronger! (+{heal} health)")
        elif potion_type == "cursed":
            loss = random.randint(10, 25)
            health -= loss
            print(f"☠️ Uh oh... that was a cursed potion! (-{loss} health)")
        else:
            gain = random.randint(10, 30)
            candy += gain
            print(f"🌈 The potion tastes weird but gives you {gain} candy!")

    elif outcome == "empty":
        print("🕸️ Cobwebs and dust... nothing but silence.")

    elif outcome == "curse":
        print("🔮 A witch’s curse fills the room!")
        curse = random.choice([
            "Your candy melts into sludge! 💧",
            "You feel your life force fading... 🦴",
            "You suddenly age 50 years... and then back again?!"
        ])
        print(curse)
        if "candy" in curse:
            candy = 0
        else:
            health -= random.randint(5, 20)

    elif outcome == "mystery":
        print("🌀 A glowing portal appears in the wall...")
        time.sleep(1)
        event = random.choice(["good", "bad", "weird"])
        if event == "good":
            gain = random.randint(20, 50)
            candy += gain
            print(f"You step through and find a candy treasure hoard! (+{gain} 🍬)")
        elif event == "bad":
            loss = random.randint(10, 30)
            health -= loss
            print(f"You wander through endless shadows... (-{loss} health)")
        else:
            print("You emerge glowing green. You feel... haunted. Nothing changes — yet.")

    if health <= 0:
        print("\n💀 You collapse as the haunted house fades into darkness...")
        print(f"Final Candy Count: {candy}")
        break

    round_num += 1
    time.sleep(1)

print("\n🕯️ Game Over. The spirits whisper, 'Thanks for playing...' 👻")