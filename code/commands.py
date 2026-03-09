from pathlib import Path
from languages import *
import random

class Print:
	name = "Print"
	activate = "print"
	syntax = "print 'String'"
	
	@staticmethod
	def execute(msg):
		if len(msg) != 1:
			print(msg[1] + "\n")
		else:
			print("Missing argument: print 'string'\n")
		return True
		
class RndNum:
	name = "Random number"
	activate = "rndnum"
	syntax = "rndnum 'int'| rndnum 'int' 'int'"
	
	@staticmethod
	def execute(msg):
		try:
			if len(msg) != 1:
				if len(msg) >= 3:
					n = random.randint(int(msg[1]), int(msg[2]))
					print(str(n) + "\n")
				else:
					n = random.randint(0, int(msg[1]))
					print(str(n) + "\n")
			else:
				print("Missing argument: rndnum 'int' 'int'\n")
				
		except ValueError:
			print("Wrong argument type: rndnum 'int' 'int'\n")
			
		return True
		
class Exe:
	name = "Executer"
	activate = "exe"
	syntax = "exe | exe loop/dev"
	
	@staticmethod
	def execute(msg):
		try:
			fullName = input("File name: ")
			path = input("Directory: ")
				
			if not Path(path + fullName).is_file():
				raise ValueError("\nError: the file doesn't exist\n")

			fullName = os.path.splitext(fullName)
				
				#fullName[0] == name
				#fullName[1] == extension
				
			lang = next((obj for obj in languages if obj.extension == fullName[1]), None)
				
			if len(msg) == 1:
				if lang != None:
					lang.exe(fullName, path)
				else:
					raise ValueError("\nError: '" + fullName[1] + "' is not a supported extension\n")

			else:
				match msg[1]:
					case "loop":
						print("")
						
						if lang != None:
							while len(input("Press ENTER to execute: ")) == 0:
								lang.exe(fullName, path)
						else:
							raise ValueError("\nError: '" + fullName[1] + "' is not a supported extension\n")
								
					case "dev":
						if lang != None:
							lang.dev(lang, fullName, path)
						else:
							raise ValueError("\nError: '" + fullName[1] + "' is not a supported extension\n")
								
					case _:
						raise ValueError("\nError: the option '" + msg[1] + "' doesn't exist\n")
						
				print("")
	
		except ValueError as e:
			print(e)
			
		return True
		
class Help:
	name = "Help"
	activate = "help"
	syntax = "help 'command'"
	
	@staticmethod
	def execute(msg):
		if len(msg) == 1:
			for command in commands:
				print(command.name + ": " + command.syntax)
				
			print("")
		else:
			command = next((obj for obj in commands if obj.activate == msg[1]), None)
				
			if command == None:
				print("\nThe command '" + msg[1] + "' doesn't exist\n")
			else:
				print(command.name + ": " + command.syntax + "\n")
		
		return True
		
class Exit:
	name = "Exit"
	activate = "exit"
	syntax = "exit"
	
	@staticmethod
	def execute(msg):
		print()
		return False
		
commands = [Print(), RndNum(), Exe(), Help(), Exit()]
