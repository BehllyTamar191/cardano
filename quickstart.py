# quickstart.py
from pycardano import *

# Choose the network (TESTNET for practice)
network = Network.TESTNET

# Paste your payment address here
address_str = "address_str"  # <-- replace with your testnet address

#  Create the address object
address = Address.from_primitive(address_str)

# 4️⃣ Connect to Blockfrost (free API for Cardano testnet)
# Sign up at https://blockfrost.io and get a project ID for testnet
blockfrost_project_id = "blockfrost_project_id"  # <-- replace this
context = BlockFrostChainContext(blockfrost_project_id, network=network)

# 5️⃣ Get UTxOs for your address (UTxOs = unspent transactions)
utxos = context.utxos(address)

# 6️⃣ Calculate total balance
total_lovelace = sum([utxo.output.amount.coin for utxo in utxos])
total_ada = total_lovelace / 1_000_000  # convert from lovelace to ADA

print(f"Wallet address: {address_str}")
print(f"Total balance: {total_ada} ADA")