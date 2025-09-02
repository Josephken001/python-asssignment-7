"""
Bank Account Simulation

Task:
- Manage simple bank accounts.
- Store accounts in dictionary { "account_number": {"name": str, "balance": float} }
- Deposit, withdraw, transfer between accounts.
- Use *args for batch deposits/withdrawals.
- Use **kwargs for flexible account creation (e.g., overdraft_limit).

// NOT FOR THIS TASK
Future OOP Extension:
- BankAccount class with methods deposit(), withdraw(), transfer().
- Bank class to manage all accounts.
"""

accounts = {}

def create_account(account_number, name, **kwargs):
    """Create an account with optional features like overdraft_limit."""
    if account_number not in accounts:
        accounts[account_number] = {
            "name": name,
            "balance": 0.0,
            **kwargs  # to adds things like overdraft_limit if provided
        }
        return f"Account created for {name}"
    return "Account already exists."
    pass

def deposit(account_number, amount):
    """Deposit money into account.
        return "Account not found!" (if account does not exists)
        return Deposited {amount} into {accounts name}'s account. if account exists
    """
    if account_number not in accounts:
        return "Account not found!"
    
    accounts[account_number]["balance"] += amount
    return f"Deposited {amount} into {accounts[account_number]['name']}'s account."
    pass

def withdraw(account_number, amount):
    """Withdraw money if balance is sufficient. else: insufficient funds"""
    if account_number not in accounts:
        return "Account not found!"
    
    account = accounts[account_number]
    balance = account["balance"]
    overdraft_limit = account.get("overdraft_limit", 0)

    if balance + overdraft_limit >= amount:
        account["balance"] -= amount
        return f"Withdrew {amount} from {account['name']}'s account."
    else:
        return "Insufficient funds!"
    pass

def transfer(from_acc, to_acc, amount):
    """Transfer money between accounts. if funds is sufficient"""
    if from_acc not in accounts or to_acc not in accounts:
        return "One or both accounts not found!"

    withdrawal_result = withdraw(from_acc, amount)
    if withdrawal_result.startswith("Withdrew"):
        deposit(to_acc, amount)
        return f"Transferred {amount} from {accounts[from_acc]['name']} to {accounts[to_acc]['name']}."
    else:
        return withdrawal_result
    pass

print(create_account("001", "Alice", overdraft_limit=500))
print(create_account("002", "Bob"))

print(deposit("001", 1000))        # Alice
print(deposit("002", 500))         # Bob

print(withdraw("001", 1200))       # Within overdraft
print(withdraw("002", 600))        # Should fail

print(transfer("001", "002", 200)) # Alice to Bob
