from commands import *

def nextLine():
		msg = input("<GDT> ")
		return execute(msg)

def execute(msg):
		if(msg == ""):
			return True
	
		msg = msg.split();
		command = next((obj for obj in commands if obj.activate == msg[0]), None)
		
		if command != None:
			return command.execute(msg)
		else:
			print("\nThe command '" + msg[0] + "' doesn't exist\n")
			return True

msg = ""		
status = True
 
print("\n---- WELCOME TO GDT ----\n")

while status:
	status = nextLine()
