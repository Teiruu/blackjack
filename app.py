from card_list import blackjack_deck, calculate_hand_value, blackjack, has_aces, calculate_soft_hand_value
import random
import time


currency = 1000
card_list = blackjack_deck
in_game = False
gameon = True
player_in = True
dealer_in = True

def calculate_and_display_hand(hand, who):
    score = calculate_hand_value(hand)
    soft_score = calculate_soft_hand_value(hand)
    if score != soft_score:
        print(f"\n{who} currently has {soft_score}/{score}")
    else:
        print(f"\n{who} currently has {score}")
    return score

while gameon:

    print("Welcome to Blackjack!")
    print(f"You have £{currency} in the bank")
    money = input("Please input the amount you wish to wager: £")
    wager = int(money)
    if wager > 0:
        currency -= wager
        in_game = True
        player_in = True
        dealer_in = True
    else:
        print("Invalid input try again")

    while in_game:


        players_hand = []
        dealers_hand = []
        while len(players_hand) < 2:
            players_hand.append(random.choice(list(card_list.keys())))
        dealers_hand.append(random.choice(list(card_list.keys())))
        print("\nPlayer Shows: ")
        for cards in players_hand:
            print(f"{cards}")
        player_score = calculate_and_display_hand(players_hand, "Player")
        if blackjack(players_hand, player_score):
            print(f"You win £{wager * 2.5}")
            currency += wager * 2.5
            in_game = False
            break
        print("\nDealer Shows: ")
        for cards in dealers_hand:
            print(f"{cards}")
        dealer_score = calculate_and_display_hand(dealers_hand, "Dealer")


        while player_in:
            if player_score == 21:
                break
            if len(players_hand) == 2:
                choice = input("\nHit = 1, Stand = 2, Double = 3\n")
                if choice == "1":
                    players_hand.append(random.choice(list(card_list.keys())))
                    print(f"\nPlayer is dealt a {players_hand[-1]}")
                    player_score = calculate_and_display_hand(players_hand, "Player")
                elif choice == "2":
                    break
                elif choice == "3":
                    if currency > wager:
                        currency -= wager
                        wager = wager * 2
                        players_hand.append(random.choice(list(card_list.keys())))
                        print(f"\nPlayer is dealt a {players_hand[-1]}")
                        player_score = calculate_and_display_hand(players_hand, "Player")
                        player_in = False
                    else:
                        print("Player does not have enough money to wager")
                        continue
                if player_score > 21:
                    print("\nYou Busted! Better luck next time")
                    player_in = False
                    in_game = False
                    break

            else:
                choice = input("\nHit = 1, Stand = 2\n")
                if choice == "1":
                    players_hand.append(random.choice(list(card_list.keys())))
                    print(f"\nPlayer is dealt a {players_hand[-1]}")
                    player_score = calculate_and_display_hand(players_hand, "Player")
                elif choice == "2":
                    break
                if player_score > 21:
                    print("\nYou Busted! Better luck next time")
                    player_in = False
                    in_game = False
                    break
        if in_game:
            while dealer_in:
                dealers_hand.append(random.choice(list(card_list.keys())))
                print(f"Dealer draws a {dealers_hand[-1]}")
                dealer_score = calculate_and_display_hand(dealers_hand, "Dealer")

                if blackjack(dealers_hand, dealer_score):
                    dealer_in = False
                    in_game = False
                    break
                time.sleep(2)
                if dealer_score >= 17 and dealer_score <= 21:
                    dealer_in = False
                    if dealer_score > player_score:
                        print("\nDealer wins, try again")
                        in_game = False

                    elif player_score > dealer_score:
                        print(f"\nCongrats you beat the dealer! You win £{wager * 2}")
                        currency += wager * 2
                        in_game = False

                    elif player_score == dealer_score:
                        print("\nPush, try again")
                        currency += wager
                        in_game = False
                if dealer_score > 21:
                    dealer_in = False
                    print(f"Dealer busts, congrats! You win £{wager * 2}")
                    currency += wager * 2
                    in_game = False

    newgame = input("\nWould you like to play again? Yes = 1, No = 2\n")
    if newgame == "1":
        continue
    elif newgame == "2":
        gameon == False
        break
    else:
        print("Invalid choice try again.")








"""For the program to work:
----------------------base rules-------------------------
1. User inputs how much they want to wager
2. Program randomly picks from the card list, it displays what card it is and the value assigned to it
3. Program gives one card to the player and one card to the dealer, then one more card to the player
4. user is given several choices, stand which does nothing so far, hit which gives the player another card the choice to hit or stand again if the value is under 21,
double which the user if they have enough currency, doubles the wager and hits for only one more card. Split can be done later
5. If the user hasn't busted by hitting over 21 and chose to stand, the dealer hits until they either bust or hit 17 or over which they will automatically stand
6. If the dealers score is lower than the player or has busted, the player gets double the wager back
----------------------extra rules-------------------------
7. if the user gets an ace which is assigned as 11, need to implement soft 11 rule as its also classed as a 1
8. if the user gets an ace with a card valued at 10, they get a blackjack, if the dealer does not have a 10 or a ace showing, pay the user 2.5x the wager instead
9. the dealer will need to deal their cards if they are showing a 10 or ace during a blackjack to make sure they don't have a blackjack also
10. push rule will need to be implemented, if the user has the same number as the dealer, the user gets their wager back
11. split will need extra work, the user can choose to split if they have 2 of the same number doesn't matter which suit
12. if split, the user needs to pay the wager again and has their cards split and 2 more cards are dealt





"""