class Account:
	def __init__(self, balance=0):
		self.__balance = balance  # Private attribute

	def deposit(self, amount):
		if amount > 0:
			self.__balance += amount
			print("Deposit successful.")
		else:
			print("Enter a positive amount.")

	def withdraw(self, amount):
		if amount <= 0:
			print("Enter a positive amount.")
		elif amount > self.__balance:
			print("Insufficient balance.")
		else:
			self.__balance -= amount
			print("Withdrawal successful.")

	def display_balance(self):
		print("Balance:", self.__balance)


account = Account()
account.deposit(10000)
account.withdraw(3000)
account.display_balance()
