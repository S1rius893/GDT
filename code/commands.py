import random
import string

class Print:
	activate = "print"
	
	@staticmethod
	def execute(msg):
		if len(msg) != 1:
			print(msg[1] + "\n")
		else:
			print("Missing argument: print 'string'\n")
		return True			
		
class Exit:
	activate = "exit"
	
	@staticmethod
	def execute(msg):
		print()
		return False
		
commands = [Print(), StrGen(), Exit()]
