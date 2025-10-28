import sys
import random
from enum import Enum

def rps():
    game_count = 0
    player_wins = 0
    python_wins = 0

    def play_rps():
        nonlocal player_wins
        nonlocal python_wins

        class RPS(Enum):
            ROCK = 1
            PAPER = 2
            SCISSOR = 3

        playerchoice = input("\nenter...\n1 for rock,\n2 for paper, or \n3 for scissor:\n\n")

        if playerchoice not in ["1","2","3"]:
            print("you must enter 1,2, or 3.")
            return play_rps()     
        
        player = int(playerchoice)

        computerchoice = random.choice("123")
        computer = int(computerchoice)
        print(f"\nyou chose {str(RPS(player)).replace('RPS.', '').title()}.")
        print(f"python chose {str(RPS(computer)).replace('RPS.', '').title()}.\n")
        print(" ")

        def decide_winner(player, computer):
            nonlocal player_wins
            nonlocal python_wins
            if player == 1 and computer == 3:
                player_wins += 1
                return "you win🥳!"
            elif player == 2 and computer == 1:
                player_wins += 1
                return "you win🥳!"
            elif player == 3 and computer == 2:
                player_wins += 1
                return "you win🥳!"
            elif player == computer:
                return "tie game😲!"
            else:
                python_wins += 1
                return "python wins🤬!"
        
        game_result = decide_winner(player,computer)
        
        print(game_result)
        nonlocal game_count
        game_count += 1

        print(f"\ngame count:{str(game_count)}")
        print(f"\nplayer wins:{str(player_wins)}")
        print(f"\npython wins:{str(python_wins)}")

        print("\nplay again?")

        while True:
            playagain = input("\nplay again?\ny for yes\nq to quit\n")
            if playagain.lower() not in ["y","q"]:
                continue
            else:
                break

        if playagain.lower() == "y":
            return play_rps()
        else:
            print("\n🥳🍾")
            print("thank you for playing\n")
            sys.exit("bye 👋👋👋")

    return play_rps
play = rps()
play()