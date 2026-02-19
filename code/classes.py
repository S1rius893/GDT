from commands import *

class Cmd:
	msg = ""
	
	@staticmethod
	def nextLine():
		msg = input("<GDT> ")
		return Cmd.execute(msg)

	@staticmethod
	def execute(msg):
		cmd = next((obj for obj in commands if obj.activate == msg[0]), None)
		print(cmd)
		return True
		
		'''
		match msg[0]:
			case "print":
				print(msg[1] + "\n")
				return True
				
			case "exit":
				return False
				
			case _:
				print("ERROR, the command " + msg[0] + " was not found\n")
				return True
		'''
