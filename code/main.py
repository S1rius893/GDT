from commands import *

def nextLine():
	msg = input("<GDT> ")
	return execute(msg)

def execute(msg):
	if(msg == ""):
		return True

	msg = msg.split();	# Splits the input into an array of strings
	command = next((obj for obj in commands if obj.activate == msg[0]), None)	# Checks whether the inputted command exists (at array[0])
		
	if command != None:
		return command.execute(msg)
	else:
		print("The command '" + msg[0] + "' doesn't exist")
		return True

msg = ""		
status = True
 
print("\n---- WELCOME TO GDT ----\n")

while status:
	status = nextLine()
