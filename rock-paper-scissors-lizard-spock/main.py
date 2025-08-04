
select_version = input("Traditional or Auto?\n>").lower()
if select_version == "traditional":
	import tictactoe
	tictactoe.splash_screen()
elif select_version == "auto":
	import faster_auto_tictactoe
	faster_auto_tictactoe.start_game()


"""
if __name__ == "__main__":
	#tictactoe.splash_screen()
	faster_auto_tictactoe.start_game()
"""
