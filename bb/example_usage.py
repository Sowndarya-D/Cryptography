"""
Example Usage of Blockchain and Cryptography based Communication System

This script demonstrates how to use the system programmatically:
1. Creating users
2. Sending encrypted messages
3. Mining messages into the blockchain
4. Retrieving and decrypting messages
5. Verifying blockchain integrity
"""

import os
import shutil
from message_system import MessageSystem

# Create a data directory
data_dir = "example_data"
if not os.path.exists(data_dir):
    os.makedirs(data_dir)

print("Blockchain and Cryptography based Communication System - Example Usage")
print("=" * 70)

# Initialize the system
print("\n1. Initializing the system...")
message_system = MessageSystem()
print("   System initialized with a new blockchain")

# Register users
print("\n2. Registering users...")
alice_id = message_system.user_manager.register_user("Alice")
bob_id = message_system.user_manager.register_user("Bob")

print(f"   Registered user: Alice (ID: {alice_id})")
print(f"   Registered user: Bob (ID: {bob_id})")

# Save user private keys
alice_file = os.path.join(data_dir, "alice_key.json")
bob_file = os.path.join(data_dir, "bob_key.json")

message_system.user_manager.save_user_private_data(alice_id, alice_file)
message_system.user_manager.save_user_private_data(bob_id, bob_file)

print(f"   Saved Alice's private key to: {alice_file}")
print(f"   Saved Bob's private key to: {bob_file}")

# Send messages
print("\n3. Sending encrypted messages...")
msg1_id = message_system.create_message(
    alice_id, bob_id, "Hello Bob! This is a secure message from Alice."
)
print(f"   Message 1: Alice → Bob (ID: {msg1_id})")

msg2_id = message_system.create_message(
    bob_id, alice_id, "Hi Alice! This is Bob responding securely."
)
print(f"   Message 2: Bob → Alice (ID: {msg2_id})")

# Mine the messages into a block
print("\n4. Mining messages into the blockchain...")
block = message_system.mine_pending_messages()
print(f"   Block mined successfully!")
print(f"   Block index: {block.index}")
print(f"   Block hash: {block.hash}")
print(f"   Messages in block: {len(block.messages)}")

# Retrieve and decrypt messages
print("\n5. Retrieving and decrypting messages...")

# Get Alice's messages
alice_messages = message_system.get_messages_for_user(alice_id)
print(f"   Alice has {len(alice_messages)} messages:")
for i, msg in enumerate(alice_messages, 1):
    sender_name = message_system.user_manager.public_directory[msg["sender_id"]]["name"]
    print(f"     Message {i}: From {sender_name}")
    print(f"       Content: {msg['content']}")

# Get Bob's messages
bob_messages = message_system.get_messages_for_user(bob_id)
print(f"\n   Bob has {len(bob_messages)} messages:")
for i, msg in enumerate(bob_messages, 1):
    sender_name = message_system.user_manager.public_directory[msg["sender_id"]]["name"]
    print(f"     Message {i}: From {sender_name}")
    print(f"       Content: {msg['content']}")

# Verify blockchain integrity
print("\n6. Verifying blockchain integrity...")
is_valid = message_system.blockchain.is_chain_valid()
print(f"   Blockchain integrity: {'VALID' if is_valid else 'INVALID'}")

# Save the system state
blockchain_file = os.path.join(data_dir, "blockchain.json")
users_file = os.path.join(data_dir, "users.json")
message_system.save_state(blockchain_file, users_file)

print("\n7. Saving system state...")
print(f"   Blockchain saved to: {blockchain_file}")
print(f"   Users directory saved to: {users_file}")

print("\nExample completed successfully!")
print("This demonstrates the core functionality of the blockchain and cryptography-based communication system.")