from pprint import pprint

class Assembler:
	
	def __init__(self, filename : str):
		
		with open(filename) as f:
			self.code : list[str] = f.read().splitlines()
		
		self.pc : int = self.code.index("MAIN")
		self.labels : dict[str , int] = {}		
		self.stack : list[int] = []
		
		for i, line in enumerate(self.code):
			if line.startswith(".") and line.endswith(":"):
				self.labels[line[1:-1]] = i
		
	def _exec(self):
		to_exec : str = self.code[self.pc]
		if to_exec.startswith("PRINT"):
			print(to_exec.split('"')[1])
		elif to_exec.startswith("JUMP"):
			
			label_name = to_exec.split(" ")[-1]
			
			if label_name not in self.labels:
				raise Exception(f"error on line {self.pc+1}: Jump to non-existent label.")
			self.stack.append(self.pc)
			self.pc = self.labels[label_name]
			
		if to_exec == "RET":
			self.pc = self.stack.pop()		
			
		
		self.pc += 1
		
		
	def run_till_finished(self):
		while self.pc != len(self.code):
			self._exec()
			
	def debug(self):
		pprint(self.labels)