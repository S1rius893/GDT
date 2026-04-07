import subprocess
import os

class Language:
	@staticmethod
	def dev(self, fullName, path):
		os.chdir(path)
		
		choice = ""
		
		while choice != "exit":
			choice = input("<dev mode> ")
			
			match choice:
				case "exe":
					self.exe(fullName, path)

				case "loop":
					while len(input("Press ENTER to execute: ")) == 0:
						self.exe(fullName, path)
					
				case "ide":
					subprocess.run(["vim", "".join(fullName)])	# not executable in vsc (or any other ide??)
					
				case "exit":
					print("Exiting dev mode...")
					
				case _:
					print("The command '" + choice + "' doesn't exist")

class Python(Language):
	extension = ".py"
	
	@staticmethod
	def exe(fullName, path):
		os.chdir(path)
		subprocess.run(["python3", "".join(fullName)])
		
class Java(Language):
	extension = ".java"
	
	@staticmethod
	def exe(fullName, path):
		os.chdir(path)
		subprocess.run(["javac", "".join(fullName)])
		subprocess.run(["java", fullName[0]])
		
class Cpp(Language):
	extension = ".cpp"
	
	@staticmethod
	def exe(fullName, path):
		os.chdir(path)
		subprocess.run(["g++", "".join(fullName), "-o", fullName[0]])
		subprocess.run(["chmod", "+x", fullName[0]])
		subprocess.run([f"./{fullName[0]}"])

class C(Language):
	extension = ".c"

	@staticmethod
	def exe(fullName, path):
		os.chdir(path);
		subprocess.run(["gcc", "".join(fullName), "-o", fullName[0]])
		subprocess.run(["chmod", "+x", fullName[0]])
		subprocess.run([f"./{fullName[0]}"])

		
languages = [Python(), Java(), Cpp(), C()]
