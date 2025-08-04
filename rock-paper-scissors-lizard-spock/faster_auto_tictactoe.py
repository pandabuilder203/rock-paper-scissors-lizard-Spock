import time, sys, os, random
from datetime import datetime
from random import randrange
from ascii import *
import csv

# variables
move_choices = {
	"rock":["rock", "r", "rc", "Rock", "ROCK"],
	"paper":["paper", "p", "pp", "pr", "Paper", "PAPER"],
	"scissors":["scissors", "s", "sc", "scs", "sr", "Scissors", "SCISSORS"],
	"lizard":["lizard", "l", "lz", "ld", "Lizard", "LIZARD"],
	"spock":["spock", "sp", "spk", "Spock", "SPOCK"]
}
options = list(move_choices.keys())
player1_score = 0
player2_score = 0
tie_count = 0
currenttime = datetime.now().strftime("%d/%m/%Y %H:%M:%S")


# save scores to csv file
def save_scores(val1, val2):
	fields = ['Date', 'P1_score', 'P2_score', 'Ties']
	rows = [[currenttime, val1, val2, tie_count]]
	with open("scores_list_auto.csv", "a") as f:
		csvwriter = csv.writer(f)
		#csvwriter.writerow(fields)
		csvwriter.writerows(rows)
	pass

# set scores back to zero
def reset_score():
	global player1_score
	global player2_score
	global tie_count
	player1_score = 0
	player2_score = 0
	tie_count = 0
	os.system('clear')

# start game
def start_game():
	num_of_rounds = int(input("How many games do you want to play?\n>"))
	num_of_games = 2500
	for i in range(num_of_rounds):
		for x in range (num_of_games):
			player1_ = random.choice(options)
			player2_ = random.choice(options)
			battle(player1_, player2_)
			print(x)
			os.system('clear')
		save_scores(player1_score, player2_score)
		reset_score()
		print(i)
	start_game()

# battle code
def battle(move1, move2):
	global player1_score
	global player2_score
	global tie_count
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
			print(
			 "The Lizard poisoned Spock. You need to put him in a torpedo and shoot him at a Planet."
			)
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
			print(
			 "The Lizard poisoned Spock. You need to put him in a torpedo and shoot him at a Planet."
			)
			player1_score = player1_score + 0
			player2_score = player2_score + 1
		if move2 in move_choices["spock"]:
			print(
			 "Since my customary farewell would appear oddly self serving, I shall simply say. Good Luck."
			)
			player1_score = player1_score + 0
			player2_score = player2_score + 0
			tie_count = tie_count + 1
	pass

