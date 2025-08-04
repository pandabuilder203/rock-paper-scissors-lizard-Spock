import time, sys, os, random
from datetime import datetime
from random import randrange
from ascii import *
import csv

# rules for game
rules = [
"""
Rules:
Rock Beats: scissors, lizard
Paper Beats: rock, spock
Scissors Beats: paper, lizard
Lizard Beats: paper, spock
Spock Beats: scissors, rock
"""
]

score = 0

# console text color values
default = "\033[0m"
black = "\033[30m"
white = "\033[37m"  
red = "\033[31m"   
green = "\033[32m"  
yellow = "\033[33m" 
blue = "\033[34m"  
purple = "\033[35m"  
cyan = "\033[36m"

# variables
move_choices = {
	"rock":["rock", "r", "rc", "Rock", "ROCK"],
	"paper":["paper", "p", "pp", "pr", "Paper", "PAPER"],
	"scissors":["scissors", "s", "sc", "scs", "sr", "Scissors", "SCISSORS"],
	"lizard":["lizard", "l", "lz", "ld", "Lizard", "LIZARD"],
	"spock":["spock", "sp", "spk", "Spock", "SPOCK"]
}

players = range(1)
action = ["One, ", "Two, ", "Three, ", "Shoot!\n"]
options = list(move_choices.keys())
player1_score = 0
player2_score = 0
tie_count = 0
currenttime = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

# slow print 
def print_slowly(text):
	for x in text:
		print(x, end=''),
		sys.stdout.flush()
		time.sleep(0.5)

# slow print fast
def print_slowly_faster(text):
	for x in text:
		print(x, end=''),
		sys.stdout.flush()
		time.sleep(0.2)

# slow print faster
def print_slowly_super_fast(text):
	for x in text:
		print(x, end=''),
		sys.stdout.flush()
		time.sleep(0.002)

# splash screen
def splash_screen():
	time.sleep(2.5)
	print(blue)
	pick_char = random.choice(options)
	print_slowly_super_fast(ascii_art[pick_char])
	time.sleep(3)
	os.system('clear')
	intro()
	pass

# intro
def intro():
	# add start menu
	print(green+"Welcome to Rock, Paper, Scissors, Lizard, Spock")
	time.sleep(2)
	start_game()
	pass

# set scores back to zero
def reset_score():
	global player1_score
	global player2_score
	player1_score = 0
	player2_score = 0
	time.sleep(3)
	os.system('clear')

# start menu
def start_menu():
	print(yellow+"Start Menu")
	start_pick = input(yellow+"\n1. Start Game\n2. Rules\n3. Moves\n4. Score\n5. Exit\n")
	"""
	- high scores
	- rules
	- moves list
	- credits
	"""
	pass

# start game
def start_game():
	# number of players
	player_choice = int(input(default+"\nHow many players? 1, 2 or 0?\n>"))
	# execute player input option
	# one player
	if player_choice == 1:
		# add number of times game should be played
		num_of_games = int(input(yellow+"How many games to win?\n>"))
		for i in range(num_of_games):
			# player one input
			player1_ = input("Player One Move\n>")
			# Computer: player two input
			player2_ = random.choice(options)
			# battle
			battle(player1_, player2_)
		if player1_score > player2_score:
			time.sleep(1.75)
			print(purple+"\nPlayer 1 Wins!\n")
			print("Best "+ str(player1_score) + " out of " + str(num_of_games))
		elif player1_score < player2_score:
			time.sleep(1.75)
			print(blue+"\nPlayer 2 Wins!\n")
			print("Best "+ str(player2_score) + " out of " + str(num_of_games))
		elif player1_score == player2_score:
			time.sleep(1.75)
			print(green+ "\nIt's a Draw!\n")
			print("Player One Score: "+str(player1_score))
			print("Player Two Score: "+str(player2_score))
		else:
			print("\nWhat just happened?\n")
		save_scores(player1_score, player2_score)
		reset_score()
		time.sleep(3.25)
		start_game()
		pass
	# two player
	if player_choice == 2:
		num_of_games = int(input(yellow+"How many games to win?\n>"))
		for i in range(num_of_games):
			# player one input
			player1_ = input("Player One Move\n>")
			# player two input
			player2_ = input("Player Two Move\n>")
			# battle 
			battle(player1_, player2_)
		if player1_score > player2_score:
			time.sleep(1.75)
			print(purple+"\nPlayer 1 Wins!\n")
			print("Best "+ str(player1_score) + " out of " + str(num_of_games))
		elif player1_score < player2_score:
			time.sleep(1.75)
			print(blue+"\nPlayer 2 Wins!\n")
			print("Best "+ str(player2_score) + " out of " + str(num_of_games))
		elif player1_score == player2_score:
			time.sleep(1.75)
			print(green+ "\nIt's a Draw!\n")
			print("Player One Score: "+str(player1_score))
			print("Player Two Score: "+str(player2_score))
		else:
			print("\nWhat just happened?\n")
		save_scores(player1_score, player2_score)
		reset_score()
		time.sleep(3.25)
		start_game()
		pass
	# computer vs computer
	if player_choice == 0:
		num_of_games = int(input("How many games do you want to play?\n>"))
		for i in range(num_of_games):
			time.sleep(1)
			# player one input
			player1_ = random.choice(options)
			# player two input
			player2_ = random.choice(options)
			# battle 
			print()
			battle(player1_, player2_)
			print(i)
			time.sleep(.25)
		if player1_score > player2_score:
			time.sleep(1.75)
			print(purple+"\nPlayer 1 Wins!\n")
			print("Best "+ str(player1_score) + " out of " + str(num_of_games))
		elif player1_score < player2_score:
			time.sleep(1.75)
			print(blue+"\nPlayer 2 Wins!\n")
			print("Best "+ str(player2_score) + " out of " + str(num_of_games))
		elif player1_score == player2_score:
			time.sleep(1.75)
			print(green+ "\nIt's a Draw!\n")
			print("Player One Score: "+str(player1_score))
			print("Player Two Score: "+str(player2_score))
		else:
			print("\nWhat just happened?\n")
		save_scores(player1_score, player2_score)
		reset_score()
		time.sleep(3.25)
		start_game()
	# out of bounds entries
	elif player_choice >= 3:
		time.sleep(1.75)
		print("That is illogical.\n")
		start_game()
	elif player_choice <= -1:
		time.sleep(1.75)
		print("That is illogical.\n")
		start_game()
		pass
	else:
		time.sleep(1.75)
		print("That is illogical.\n")
		start_game()

# battle code
def battle(move1, move2):
	global player1_score
	global player2_score
	global tie_count
	time.sleep(2)
	os.system('clear')
	print_slowly_faster(red+"Battle Called\n")
	time.sleep(1.25)
	print(default)
	print_slowly(action)
	print(purple+"Player One : "+ str(move1))
	print(blue+"Player Two : "+ str(move2))
	print(black)
	time.sleep(2.25)
	# rock
	if move1 in move_choices["rock"]:
		if move2 in move_choices["rock"]:
			print("Double Rocks broke eachother, enjoy the cool geode inside.")
			player1_score = player1_score + 0
			player2_score = player2_score + 0
			tie_count = tie_count + 1
		if move2 in move_choices["paper"]:
			print("Paper beats rock, everyone knows that.")
			player1_score = player1_score + 0
			player2_score = player2_score + 1
		if move2 in move_choices["scissors"]:
			print("The rock crushed those scissors. How sad :(")
			player1_score = player1_score + 1
			player2_score = player2_score + 0
		if move2 in move_choices["lizard"]:
			print("That poor lizard couldn't poison the rock and got crushed.")
			player1_score = player1_score + 1
			player2_score = player2_score + 0
		if move2 in move_choices["spock"]:
			print("Spock vaporized that rock. Hopefully it wasn't a Horta")
			player1_score = player1_score + 0
			player2_score = player2_score + 1
		pass
	# paper
	if move1 in move_choices["paper"]:
		if move2 in move_choices["rock"]:
			print("Paper beats rock, everyone knows that.")
			player1_score = player1_score + 1
			player2_score = player2_score + 0
		if move2 in move_choices["paper"]:
			print("Two Sheets of paper. Try not to get cut.")
			player1_score = player1_score + 0
			player2_score = player2_score + 0
			tie_count = tie_count + 1
		if move2 in move_choices["scissors"]:
			print("The scissors cut the paper like butter.")
			player1_score = player1_score + 0
			player2_score = player2_score + 1
		if move2 in move_choices["lizard"]:
			print("Your paper was a nice snack for the Lizard.")
			player1_score = player1_score + 0
			player2_score = player2_score + 1
		if move2 in move_choices["spock"]:
			print("The paper disproved Spock. Live long and prosper")
			player1_score = player1_score + 1
			player2_score = player2_score + 0
		pass
	# scissors
	if move1 in move_choices["scissors"]:
		if move2 in move_choices["rock"]:
			print("The rock crushed those scissors. How sad :(")
			player1_score = player1_score + 0
			player2_score = player2_score + 1
		if move2 in move_choices["paper"]:
			print("The scissors cut the paper like butter.")
			player1_score = player1_score + 1
			player2_score = player2_score + 0
		if move2 in move_choices["scissors"]:
			print("You scissored eachother.")
			player1_score = player1_score + 0
			player2_score = player2_score + 0
			tie_count = tie_count + 1
		if move2 in move_choices["lizard"]:
			print("The Lizard was decapitated.")
			player1_score = player1_score + 1
			player2_score = player2_score + 0
		if move2 in move_choices["spock"]:
			print("Spock smashed the scissors. Ouch..")
			player1_score = player1_score + 0
			player2_score = player2_score + 1
		pass
	# lizard
	if move1 in move_choices["lizard"]:
		if move2 in move_choices["rock"]:
			print("That poor lizard couldn't poison the rock and got crushed.")
			player1_score = player1_score + 0
			player2_score = player2_score + 1
		if move2 in move_choices["paper"]:
			print("Your paper was a nice snack for the Lizard.")
			player1_score = player1_score + 1
			player2_score = player2_score + 0
		if move2 in move_choices["scissors"]:
			print("The Lizard was decapitated.")
			player1_score = player1_score + 0
			player2_score = player2_score + 1
		if move2 in move_choices["lizard"]:
			print("Your lizards poisoned eachother, they need to rest for awhile.")
			player1_score = player1_score + 0
			player2_score = player2_score + 0
			tie_count = tie_count + 1
		if move2 in move_choices["spock"]:
			print("The Lizard poisoned Spock. You need to put him in a torpedo and shoot him at a Planet.")
			player1_score = player1_score + 1
			player2_score = player2_score + 0
		pass

	# spock
	if move1 in move_choices["spock"]:
		if move2 in move_choices["rock"]:
			print("Spock vaporized that rock. Hopefully it wasn't a Horta")
			player1_score = player1_score + 1
			player2_score = player2_score + 0
		if move2 in move_choices["paper"]:
			print("The paper disproved Spock. Live long and prosper")
			player1_score = player1_score + 0
			player2_score = player2_score + 1
		if move2 in move_choices["scissors"]:
			print("Spock smashed the scissors. Ouch..")
			player1_score = player1_score + 1
			player2_score = player2_score + 0
		if move2 in move_choices["lizard"]:
			print("The Lizard poisoned Spock. You need to put him in a torpedo and shoot him at a Planet.")
			player1_score = player1_score + 0
			player2_score = player2_score + 1
		if move2 in move_choices["spock"]:
			print("Since my customary farewell would appear oddly self serving, I shall simply say. Good Luck.")
			player1_score = player1_score + 0
			player2_score = player2_score + 0
			tie_count = tie_count + 1

# save scores to csv file
def save_scores(val1, val2):
	fields = ['Date', 'P1_score', 'P2_score', 'Ties']
	rows = [[currenttime, f'Player 1 Score: {val1}', f'Player 2 score: {val2}', f'Ties: {tie_count}']]
	with open("scores_list.csv", "a") as f:
		csvwriter = csv.writer(f)
		#csvwriter.writerow(fields)
		csvwriter.writerows(rows)
	pass


splash_screen()



"""
Updates
- save scores to csv
	- date
	- p1 score
	- p2 score
	- ties
	- total games played
- start menu
	- high scores
	- rules
	- moves list
	- credits
- game over screen
- game over, restart at splash screen
"""