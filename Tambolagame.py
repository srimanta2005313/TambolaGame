import random
def create_players():
    print("Welcome to Tambola Game")

    while True:
        p = input("Enter number of players: ")

        if p.isdigit():
            p = int(p)
            if p > 0:
                break
            else:
                print("Please enter a number greater than 0.")
        else:
            print("Invalid input. Please enter a valid number.")

    players = {}

    for i in range(1, p + 1):
        ticket = set(random.sample(range(1, 21), 5))
        players[f"Player {i}"] = ticket
        print("Player", i, "Ticket:", ticket)

    return players


def play_game(players):
    numbers_left = list(range(1, 21))
    match = {player: 0 for player in players}
    winner = None

    print("\nGame Started\n")

    while numbers_left and not winner:
        choice = input("Press Enter the number: ")

        if choice.strip() != "":
            if choice.isdigit():
                num = int(choice)
            else:
                print("Invalid input. Enter a valid number.")
                continue

            if num not in numbers_left:
                print("Number already used or invalid. Try again.")
                continue
        else:
            num = random.choice(numbers_left)

        numbers_left.remove(num)
        print("Number Called:", num)

        for player, ticket in players.items():
            if num in ticket:
                match[player] += 1
                print(player, "matched. Total Matches:", match[player])

                if match[player] == 5:
                    winner = player
                    break

        print("----------------------")

    return winner


def show_result(winner):
    ask = input("Do you want to see the winner? (yes/no): ").lower()

    if ask == "yes":
        print("\nRESULT")
        if winner:
            print(winner, "won by matching 5 numbers first.")
        else:
            print("No winner.")
    else:
        print("Result not displayed.")


def main():
    players = create_players()
    winner = play_game(players)
    show_result(winner)


main()
