import random

def spin_wheel():
    # This will return True for a win (Red) and False for a loss(Black/Green)

    return random.random() < (18 / 38)

def play_session(starting_bankroll, base_bet, target_bankroll, max_bet):
    bankroll = starting_bankroll
    current_bet = base_bet
    current_streak = 0
    longest_streak = 0

    while bankroll < target_bankroll and bankroll >= current_bet and current_bet <= max_bet:
        won = spin_wheel()

        if won:
            current_streak = 0
            bankroll += current_bet
            current_bet = base_bet
        else:
            bankroll -= current_bet
            current_bet *= 2
            current_streak += 1

            if current_streak > longest_streak:
                longest_streak = current_streak
    return bankroll, longest_streak


def run_simulation(num_trials):
    win = 0
    max_bet = 250
    total_ending_money = 0
    starting_bankroll = 1000
    target_bankroll = 1200
    max_losing_streak = 0


    for x in range(num_trials):
        result, session_streak = play_session(starting_bankroll, 10, target_bankroll, max_bet)
        total_ending_money += result

        if result >= target_bankroll:
            win += 1

        if session_streak > max_losing_streak:
            max_losing_streak = session_streak

    win_rate = (win / num_trials) * 100
    average_ending = total_ending_money / num_trials

    print(f"Simulated {num_trials} sesssions:")
    print(f"Win rate was {win_rate:.2f}%")
    print(f"Average bankroll was ${average_ending:.2f}")
    print(f"Longest losing streak was {max_losing_streak} spins in a row")


run_simulation(1000000)







