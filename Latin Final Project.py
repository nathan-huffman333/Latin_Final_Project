import os
import random
import shutil
from title import print_ascii_art

class Gladiator:
    BUY_PRICES = {"novice": 2000, "trained": 5000, "elite": 10000}
    SELL_PRICES = {"novice": 1500, "trained": 4000, "elite": 8000}

    def __init__(self, tier="novice"):
        self.tier = tier
        self.level = 0

    def __str__(self):
        return f"{self.tier.title()} Gladiator"

    def level_up(self):
        """Increase level and promote tier if max level reached."""
        if self.tier == "elite":
            return False  # elite cannot promote further
        self.level += 1
        promoted = False
        if self.level > 3:
            self.level = 0
            if self.tier == "novice":
                self.tier = "trained"
            else:
                self.tier = "elite"
            promoted = True
        return promoted


class Lanista:
    UPKEEP_PER_GLADIATOR = 100
    SURVIVAL_PAYOUT = 100
    NOVICE_DEATH_PAYOUT = 2000
    TRAINED_DEATH_PAYOUT = 4000
    ELITE_DEATH_PAYOUT = 6000

    def __init__(self, money=40000):
        self.money = money
        self.gladiators = []

    def count_by_tier(self, tier):
        return sum(g.tier == tier for g in self.gladiators)

    def buy_gladiator(self, tier, quantity=1):
        tier_map = {"1": "novice", "2": "trained", "3": "elite"}
        if tier not in tier_map:
            return False
        tier_name = tier_map[tier]
        cost_per = Gladiator.BUY_PRICES[tier_name]
        total_cost = cost_per * quantity

        # All-or-nothing check
        if self.money >= total_cost:
            self.money -= total_cost
            for _ in range(quantity):
                self.gladiators.append(Gladiator(tier_name))
            return True
        else:
            return False

    def sell_gladiator(self, tier, quantity=1):
        tier_map = {"1": "novice", "2": "trained", "3": "elite"}
        if tier not in tier_map:
            return False
        tier_name = tier_map[tier]
        available = self.count_by_tier(tier_name)

        # All-or-nothing: only sell if enough exist
        if available >= quantity:
            sold = 0
            for g in self.gladiators[:]:  # iterate over a copy
                if g.tier == tier_name and sold < quantity:
                    self.gladiators.remove(g)
                    self.money += Gladiator.SELL_PRICES[tier_name]
                    sold += 1
            return True
        else:
            return False

    def pay_upkeep(self):
        total_cost = len(self.gladiators) * self.UPKEEP_PER_GLADIATOR
        self.money -= total_cost
        return total_cost

    def send_to_fight(self):
        results = {"wins": 0, "survive": 0, "deaths": 0}
        prize_money = 0
        compensation_money = 0
        rent_fee = 0
        promoted_gladiators = []

        dead_gladiators = []

        for g in self.gladiators:
            original_tier = g.tier
            if g.tier == "novice":
                rent_fee += 500
            elif g.tier == "trained":
                rent_fee += 1000
            elif g.tier == "elite":
                rent_fee += 4000
            self.money += rent_fee

            roll = random.randint(1, 10)

            if roll <= 4:  # Win
                self.money += self.SURVIVAL_PAYOUT
                prize_money += self.SURVIVAL_PAYOUT
                results["wins"] += 1
                if g.level_up():
                    promoted_gladiators.append((original_tier, g.tier))
            elif roll <= 9:  # Survive
                self.money += self.SURVIVAL_PAYOUT
                prize_money += self.SURVIVAL_PAYOUT
                results["survive"] += 1
            else:  # Die
                if g.tier == "novice":
                    prize_money += self.NOVICE_DEATH_PAYOUT
                    compensation_money += self.NOVICE_DEATH_PAYOUT
                elif g.tier == "trained":
                    prize_money += self.TRAINED_DEATH_PAYOUT
                    compensation_money += self.TRAINED_DEATH_PAYOUT
                elif g.tier == "elite":
                    prize_money += self.ELITE_DEATH_PAYOUT
                    compensation_money += self.ELITE_DEATH_PAYOUT
                results["deaths"] += 1
                dead_gladiators.append(g)

        for g in dead_gladiators:
            self.gladiators.remove(g)

        return results, prize_money, compensation_money, promoted_gladiators, rent_fee


def main_menu():
    os.system('cls')
    print_ascii_art("PATI PRO DIVITIIS MEIS")
    print("\n")
    print("PRESS ENTER TO BEGIN.".center(shutil.get_terminal_size().columns))
    print(input())
    os.system('cls')

    print_ascii_art("INSTRUCTIONS")
    print("\n")
    print("YOU ARE A LANISTA, A GLADIATOR MANAGER WHO BUYS, MAINTAINS, AND SELLS GLADIATORS FOR PROFIT, ALL AS THEY APPRECIATE IN VALUE FROM THE GLORY OF SUCCESSFUL COMBATS.".center(shutil.get_terminal_size().columns))
    print("IT IS THE YEAR 177 CE AND YOU HAVE 5 YEARS TO MAKE ENOUGH MONEY (1,000,000 SESTERCES) TO RETIRE AS A RICH AND SUCCESSFUL INVESTOR.".center(shutil.get_terminal_size().columns))
    print("THERE IS A BATTLE EVERY MONTH WHERE YOUR GLADIATORS WILL FIGHT TO WIN, SURVIVE, OR DIE.".center(shutil.get_terminal_size().columns))
    print()
    print("AS GLADIATORS WIN, THEIR VALUE AND TIER CAN INCREASE AS THEY GAIN POPULARITY. SELL THEM OFF AFTER THEY'VE MADE A NAME FOR THEMSELVES FOR A NICE PROFIT.".center(shutil.get_terminal_size().columns))
    print("HOWEVER, HOUSING YOUR GLADIATORS CAN BE COSTLY. REQUIRING YOU TO PAY 100 SESTERCES PER GLADIATOR EVERY MONTH.".center(shutil.get_terminal_size().columns))
    print("IT IS NOT THE PRIZE MONEY YOUR INTERESTED IN. WHILE A LOT FOR SOME, IT'S PETTY CASH TO YOU. NO, IT'S SELLING OFF FAMOUS GLADIATORS WHERE ALL THE MONEY'S AT.".center(shutil.get_terminal_size().columns))
    print()
    print("GOOD LUCK AND GROW YOUR WEALTH.".center(shutil.get_terminal_size().columns))
    print("\n")
    print("PRESS ENTER TO CONTINUE.".center(shutil.get_terminal_size().columns))
    print(input())
    os.system('cls')


def display_status(player, month, year, total_months):
    print(f"---YOUR GLADIATORS---".center(shutil.get_terminal_size().columns))
    print(f"NOVICE : {player.count_by_tier('novice')}".center(shutil.get_terminal_size().columns))
    print(f"TRAINED : {player.count_by_tier('trained')}".center(shutil.get_terminal_size().columns))
    print(f"ELITE : {player.count_by_tier('elite')}".center(shutil.get_terminal_size().columns))
    print("\n")
    print(f"CURRENT DATE: {month} / {year} CE".center(shutil.get_terminal_size().columns))
    print(f"MONTHS THAT REMAIN: {total_months}".center(shutil.get_terminal_size().columns))
    print("\n")
    print(f"MONEY REMAINING: {player.money} SESTERCES".center(shutil.get_terminal_size().columns))
    print("\n")


def main():
    main_menu()
    player = Lanista()
    total_months = 60
    current_month = 1
    current_year = 177
    goal_money = 1000000

    while total_months > 0:
        os.system('cls')
        print_ascii_art("MAKE YOUR CHOICE")
        print("\n")
        print("1. BUY GLADIATOR".center(shutil.get_terminal_size().columns))
        print("2. SELL GLADIATOR".center(shutil.get_terminal_size().columns))
        print("3. SEND TO BATTLE".center(shutil.get_terminal_size().columns))
        print("4. QUIT".center(shutil.get_terminal_size().columns))
        print("\n")
        display_status(player, current_month, current_year, total_months)

        choice = input("CHOOSE OPTION (1/2/3/4): ").strip()
        os.system('cls')

        # BUY
        if choice == "1":
            print_ascii_art("INVEST NOW")
            print("\n")
            print("PURCHASE GLADIATOR(S).".center(shutil.get_terminal_size().columns))
            print()
            print("0. NONE - RETURN TO MENU".center(shutil.get_terminal_size().columns))
            print("1. NOVICE - 2,000 SESTERCES".center(shutil.get_terminal_size().columns))
            print("2. TRAINED - 5,000 SESTERCES".center(shutil.get_terminal_size().columns))
            print("3. ELITE - 10,000 SESTERCES".center(shutil.get_terminal_size().columns))
            print("\n")
            display_status(player, current_month, current_year, total_months)

            tier_choice = input("CHOOSE GLADIATOR SKILL LEVEL (0/1/2/3): ").strip()
            if tier_choice == "0":
                continue

            elif tier_choice in ("1", "2", "3"):
                quantity = int(input("HOW MANY GLADIATORS WILL YOU PURCHASE?: ").strip())
                if player.buy_gladiator(tier_choice, quantity):
                    os.system('cls')
                    print_ascii_art("GREAT CHOICE")
                    print("\n")
                    print(f"YOU PURCHASED {quantity} {['','NOVICE','TRAINED','ELITE'][int(tier_choice)]} GLADIATOR(S).".center(shutil.get_terminal_size().columns))
                else:
                    os.system('cls')
                    print_ascii_art("NICE TRY")
                    print("\n")
                    print("YOU CANNOT AFFORD THIS MANY GLADIATORS.".center(shutil.get_terminal_size().columns))
            else:
                os.system('cls')
                print_ascii_art("NICE TRY")
                print("\n")
                print("YOU CANNOT AFFORD THIS MANY GLADIATORS.".center(shutil.get_terminal_size().columns))
            print("\n")
            display_status(player, current_month, current_year, total_months)
            print("PRESS ENTER TO CONTINUE.".center(shutil.get_terminal_size().columns))
            print(input())

        # SELL
        elif choice == "2":
            print_ascii_art("SELL FOR PROFIT")
            print("\n")
            print("SELL GLADIATOR(S).".center(shutil.get_terminal_size().columns))
            print()
            print("0. NONE - RETURN TO MENU".center(shutil.get_terminal_size().columns))
            print("1. NOVICE - 1,500 SESTERCES".center(shutil.get_terminal_size().columns))
            print("2. TRAINED - 4,000 SESTERCES".center(shutil.get_terminal_size().columns))
            print("3. ELITE - 8,000 SESTERCES".center(shutil.get_terminal_size().columns))
            print()
            display_status(player, current_month, current_year, total_months)

            if not player.gladiators:
                print("YOU HAVE NO GLADIATORS TO SELL.".center(shutil.get_terminal_size().columns))
                print()
                print("PRESS ENTER TO CONTINUE.".center(shutil.get_terminal_size().columns))
                print(input())
                continue

            tier_choice = input("CHOOSE GLADIATOR SKILL LEVEL (0/1/2/3): ").strip()
            if tier_choice == "0":
                continue
            elif tier_choice in ("1", "2", "3"):
                quantity = int(input("HOW MANY GLADIATORS WILL YOU SELL?: ").strip())
                if player.sell_gladiator(tier_choice, quantity):
                    os.system('cls')
                    print_ascii_art("PLEASURE DOING BUSINESS")
                    print("\n")
                    print(f"YOU SOLD {quantity} {['','NOVICE','TRAINED','ELITE'][int(tier_choice)]} GLADIATOR(S).".center(shutil.get_terminal_size().columns))
                    print("\n")
                else:
                    os.system('cls')
                    print_ascii_art("NICE TRY")
                    print("\n")
                    print("YOU DO NOT HAVE THAT MANY GLADIATORS TO SELL.".center(shutil.get_terminal_size().columns))
            else:
                os.system('cls')
                print_ascii_art("NICE TRY")
                print("\n")
                print("YOU DO NOT HAVE THAT MANY GLADIATORS TO SELL.".center(shutil.get_terminal_size().columns))
            display_status(player, current_month, current_year, total_months)
            print("PRESS ENTER TO CONTINUE.".center(shutil.get_terminal_size().columns))
            print(input())

        # SEND TO BATTLE
        elif choice == "3" and len(player.gladiators) > 0:
            month_cost = player.pay_upkeep()
            results, prize, compensation, promoted, rent_fee = player.send_to_fight()

            total_months -= 1
            current_month += 1
            if current_month > 12:
                current_month = 1
                current_year += 1

            os.system('cls')
            print_ascii_art("O VICTORIA")
            print("\n")
            print(f"YOU RENT OUT ALL OF YOUR GLADIATORS AND EARN A TOTAL OF {rent_fee} SESTERCES.".center(shutil.get_terminal_size().columns))
            print()
            if promoted:
                for old, new in promoted:
                    print("GLADIATOR PROMOTED!".center(shutil.get_terminal_size().columns))
                    print(f"A {old.upper()} GLADIATOR HAS GAINED SKILL AND STATUS AND HAS BECOME A(N) {new.upper()} GLADIATOR.".center(shutil.get_terminal_size().columns))
                    print()
            print(f"WINS: {results['wins']}     SURVIVALS: {results['survive']}     DEATHS: {results['deaths']}".center(shutil.get_terminal_size().columns))
            print("\n")
            print(f"PRIZE MONEY EARNED: {prize}    COMPENSATION FROM DEATHS: {compensation}".center(shutil.get_terminal_size().columns))
            print(f"YOU PAID {month_cost} SESTERCES OVER THE COURSE OF THE MONTH AS UPKEEP.".center(shutil.get_terminal_size().columns))
            print("\n")
            display_status(player, current_month, current_year, total_months)
            
            print("PRESS ENTER TO CONTINUE.".center(shutil.get_terminal_size().columns))
            print(input())

            if player.money >= goal_money:  # Win Condition.
                os.system('cls')
                print_ascii_art("CONGRATULATIONS")
                print("\n")
                print("YOU HAVE REACHED 1,000,000 SESTERCES. GREAT JOB LANISTA! YOU CAN NOW RETIRE SUCCESSFULLY AS A WEALTHY INVESTOR.".center(shutil.get_terminal_size().columns))
                print("\n")
                print("GLORY TO THE ROMAN EMPIRE!".center(shutil.get_terminal_size().columns))
                print()
                print("FINAL STATS:".center(shutil.get_terminal_size().columns))
                print()
                display_status(player, current_month, current_year, total_months)
                print("PRESS ENTER TO QUIT THE GAME.".center(shutil.get_terminal_size().columns))
                print(input())
                os.system('cls')
                break

            if total_months == 0 and player.money < goal_money:  # Player Loses.
                os.system('cls')
                print_ascii_art("FAILURE")
                print("\n")
                print("YOU HAVE FAILED TO REACHED 1,000,000 SESTERCES WITHIN 5 YEARS. HOW EMBARASSING IT MUST FEEL TO LIVE AMONG THE COMMON FOLK.".center(shutil.get_terminal_size().columns))
                print()
                print("FINAL STATS:".center(shutil.get_terminal_size().columns))
                print()
                display_status(player, current_month, current_year, total_months)
                print("PRESS ENTER TO QUIT THE GAME.".center(shutil.get_terminal_size().columns))
                print(input())
                os.system('cls')
                break
        
        elif choice == "3" and len(player.gladiators) < 1:
            total_months -= 1
            current_month += 1
            if current_month > 12:
                current_month = 1
                current_year += 1

            os.system('cls')
            print_ascii_art("MONEY LOST")
            print("\n")
            print("A MONTH GOES BY AND YOU DID NOT HAVE ANY GLADIATORS READY TO RENT OUT FOR TODAY'S BATTLE.".center(shutil.get_terminal_size().columns))
            print("ANOTHER LANISTA REAPS THE BENEFIT THAT COULD HAVE BEEN YOURS.".center(shutil.get_terminal_size().columns))
            print("\n")
            display_status(player, current_month, current_year, total_months)
            print("PRESS ENTER TO CONTINUE.".center(shutil.get_terminal_size().columns))
            print(input())

            if player.money >= goal_money:  # Win Condition.
                os.system('cls')
                print_ascii_art("CONGRATULATIONS")
                print("\n")
                print("YOU HAVE REACHED 1,000,000 SESTERCES. GREAT JOB LANISTA! YOU CAN NOW RETIRE SUCCESSFULLY AS A WEALTHY INVESTOR.".center(shutil.get_terminal_size().columns))
                print("\n")
                print("GLORY TO THE ROMAN EMPIRE!".center(shutil.get_terminal_size().columns))
                print()
                print("FINAL STATS:".center(shutil.get_terminal_size().columns))
                print()
                display_status(player, current_month, current_year, total_months)
                print("PRESS ENTER TO QUIT THE GAME.".center(shutil.get_terminal_size().columns))
                print(input())
                os.system('cls')
                break

            if total_months == 0 and player.money < goal_money:  # Player Loses.
                os.system('cls')
                print_ascii_art("FAILURE")
                print("\n")
                print("YOU HAVE FAILED TO REACHED 1,000,000 SESTERCES WITHIN 5 YEARS. HOW EMBARASSING IT MUST FEEL TO LIVE AMONG THE COMMON FOLK.".center(shutil.get_terminal_size().columns))
                print()
                print("FINAL STATS:".center(shutil.get_terminal_size().columns))
                print()
                display_status(player, current_month, current_year, total_months)
                print("PRESS ENTER TO QUIT THE GAME.".center(shutil.get_terminal_size().columns))
                print(input())
                os.system('cls')
                break

        # QUIT
        elif choice == "4":
            break


if __name__ == "__main__":
    main()