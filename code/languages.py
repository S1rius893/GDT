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
					
				case "ide":
					subprocess.run(["vim", "".join(fullName)])
					
				case "exit":
					print("Exiting dev mode...")
					
				case _:
					print("\nThe command '" + choice + "' doesn't exist\n")

class Python(Language):
	extension = ".py"
	
	@staticmethod
	def exe(fullName, path):
		print("")
		os.chdir(path)
		subprocess.run(["python3", "".join(fullName)])
		print("")
		
class Java(Language):
	extension = ".java"
	
	@staticmethod
	def exe(fullName, path):
		print("")
		os.chdir(path)
		subprocess.run(["javac", "".join(fullName)])
		subprocess.run(["java", fullName[0]])
		print("")
		
class Cpp(Language):
	extension = ".cpp"
	
	@staticmethod
	def exe(fullName, path):
		print("")
		os.chdir(path)
		subprocess.run(["g++", "".join(fullName), "-o", fullName[0]])
		subprocess.run(["chmod", "+x", fullName[0]])
		subprocess.run([f"./{fullName[0]}"])
		print("")
		
languages = [Python(), Java(), Cpp()]
