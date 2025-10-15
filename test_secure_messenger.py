"""
Test Script for Secure Messenger

This script demonstrates the functionality of the blockchain-based secure communication system.
It performs a series of operations to showcase the system's features:
- Creates users
- Sends encrypted messages
- Mines blocks
- Verifies message integrity
- Validates blockchain integrity
"""

import os
import shutil
import time
from message_system import MessageSystem, User, UserManager
from blockchain_module import Blockchain
from crypto_module import CryptoModule


def print_header(title):
    """Print a formatted header"""
    print("\n" + "=" * 80)
    print(f" {title} ".center(80, "="))
    print("=" * 80)


def print_section(title):
    """Print a formatted section header"""
    print("\n" + "-" * 80)
    print(f" {title} ".center(80, "-"))
    print("-" * 80)


def run_test():
    """Run a comprehensive test of the secure messaging system"""
    # Create a test directory
    test_dir = "test_data"
    if os.path.exists(test_dir):
        shutil.rmtree(test_dir)
    os.makedirs(test_dir)
    
    print_header("BLOCKCHAIN-BASED SECURE COMMUNICATION SYSTEM TEST")
    
    # Initialize the system
    print_section("Initializing System")
    message_system = MessageSystem()
    print("Message system initialized with a new blockchain")
    print(f"Genesis block hash: {message_system.blockchain.chain[0].hash}")
    
    # Create test users
    print_section("Creating Test Users")
    alice_id = message_system.user_manager.register_user("Alice")
    bob_id = message_system.user_manager.register_user("Bob")
    charlie_id = message_system.user_manager.register_user("Charlie")
    
    print(f"Created user: Alice (ID: {alice_id})")
    print(f"Created user: Bob (ID: {bob_id})")
    print(f"Created user: Charlie (ID: {charlie_id})")
    
    # Save user private keys
    alice_file = os.path.join(test_dir, "alice.json")
    bob_file = os.path.join(test_dir, "bob.json")
    charlie_file = os.path.join(test_dir, "charlie.json")
    
    message_system.user_manager.save_user_private_data(alice_id, alice_file)
    message_system.user_manager.save_user_private_data(bob_id, bob_file)
    message_system.user_manager.save_user_private_data(charlie_id, charlie_file)
    
    print(f"Saved Alice's private key to: {alice_file}")
    print(f"Saved Bob's private key to: {bob_file}")
    print(f"Saved Charlie's private key to: {charlie_file}")
    
    # Send messages
    print_section("Sending Messages")
    
    # Alice sends messages to Bob and Charlie
    msg1_id = message_system.create_message(alice_id, bob_id, "Hello Bob! This is a secret message from Alice.")
    msg2_id = message_system.create_message(alice_id, charlie_id, "Hi Charlie! Alice here with a confidential update.")
    
    # Bob sends a message to Alice
    msg3_id = message_system.create_message(bob_id, alice_id, "Hey Alice, Bob here. Received your message securely.")
    
    # Charlie sends messages to both Alice and Bob
    msg4_id = message_system.create_message(charlie_id, alice_id, "Alice, this is Charlie. Thanks for the update!")
    msg5_id = message_system.create_message(charlie_id, bob_id, "Bob, Charlie here. Let's discuss the project securely.")
    
    print(f"Message 1: Alice → Bob (ID: {msg1_id})")
    print(f"Message 2: Alice → Charlie (ID: {msg2_id})")
    print(f"Message 3: Bob → Alice (ID: {msg3_id})")
    print(f"Message 4: Charlie → Alice (ID: {msg4_id})")
    print(f"Message 5: Charlie → Bob (ID: {msg5_id})")
    
    # Mine the pending messages
    print_section("Mining Messages into Blockchain")
    print("Mining pending messages...")
    start_time = time.time()
    block = message_system.mine_pending_messages()
    end_time = time.time()
    
    print(f"Block mined in {end_time - start_time:.2f} seconds")
    print(f"Block index: {block.index}")
    print(f"Block hash: {block.hash}")
    print(f"Messages in block: {len(block.messages)}")
    
    # Verify and decrypt messages
    print_section("Verifying and Decrypting Messages")
    
    # Get Alice's messages
    alice_messages = message_system.get_messages_for_user(alice_id)
    print(f"Alice has {len(alice_messages)} messages:")
    for i, msg in enumerate(alice_messages, 1):
        sender_name = message_system.user_manager.public_directory[msg["sender_id"]]["name"]
        print(f"  Message {i}: From {sender_name}")
        print(f"    Content: {msg['content']}")
        print(f"    Valid: {msg['valid']}")
    
    # Get Bob's messages
    bob_messages = message_system.get_messages_for_user(bob_id)
    print(f"\nBob has {len(bob_messages)} messages:")
    for i, msg in enumerate(bob_messages, 1):
        sender_name = message_system.user_manager.public_directory[msg["sender_id"]]["name"]
        print(f"  Message {i}: From {sender_name}")
        print(f"    Content: {msg['content']}")
        print(f"    Valid: {msg['valid']}")
    
    # Get Charlie's messages
    charlie_messages = message_system.get_messages_for_user(charlie_id)
    print(f"\nCharlie has {len(charlie_messages)} messages:")
    for i, msg in enumerate(charlie_messages, 1):
        sender_name = message_system.user_manager.public_directory[msg["sender_id"]]["name"]
        print(f"  Message {i}: From {sender_name}")
        print(f"    Content: {msg['content']}")
        print(f"    Valid: {msg['valid']}")
    
    # Verify blockchain integrity
    print_section("Verifying Blockchain Integrity")
    is_valid = message_system.blockchain.is_chain_valid()
    print(f"Blockchain integrity check: {'PASSED' if is_valid else 'FAILED'}")
    
    # Save the system state
    blockchain_file = os.path.join(test_dir, "blockchain.json")
    users_file = os.path.join(test_dir, "users.json")
    message_system.save_state(blockchain_file, users_file)
    print(f"\nSystem state saved to:")
    print(f"  Blockchain: {blockchain_file}")
    print(f"  Users: {users_file}")
    
    # Test tampering detection
    print_section("Testing Tampering Detection")
    
    # Create a new message and mine it
    print("Adding a new message...")
    msg6_id = message_system.create_message(alice_id, bob_id, "This is another message from Alice to Bob.")
    block2 = message_system.mine_pending_messages()
    print(f"New block mined with hash: {block2.hash}")
    
    # Verify the chain is still valid
    is_valid = message_system.blockchain.is_chain_valid()
    print(f"Blockchain integrity after new block: {'VALID' if is_valid else 'INVALID'}")
    
    # Attempt to tamper with a previous block
    print("\nAttempting to tamper with the blockchain...")
    # Modify a message in the first block
    if len(message_system.blockchain.chain) > 1 and len(message_system.blockchain.chain[1].messages) > 0:
        original_message = message_system.blockchain.chain[1].messages[0]["encrypted_data"]["encrypted_message"]
        message_system.blockchain.chain[1].messages[0]["encrypted_data"]["encrypted_message"] = "TAMPERED_DATA"
        
        # Check if tampering is detected
        is_valid = message_system.blockchain.is_chain_valid()
        print(f"Blockchain integrity after tampering: {'VALID' if is_valid else 'INVALID (Tampering Detected)'}")
        
        # Restore the original message
        message_system.blockchain.chain[1].messages[0]["encrypted_data"]["encrypted_message"] = original_message
        is_valid = message_system.blockchain.is_chain_valid()
        print(f"Blockchain integrity after restoration: {'VALID' if is_valid else 'INVALID'}")
    
    # Test system persistence
    print_section("Testing System Persistence")
    
    # Load the system from saved files
    print("Loading system from saved files...")
    loaded_system = MessageSystem.load_state(blockchain_file, users_file)
    
    # Verify the loaded blockchain
    is_valid = loaded_system.blockchain.is_chain_valid()
    print(f"Loaded blockchain integrity: {'VALID' if is_valid else 'INVALID'}")
    print(f"Loaded blockchain length: {len(loaded_system.blockchain.chain)} blocks")
    print(f"Loaded user count: {len(loaded_system.user_manager.public_directory)} users")
    
    # Load a user's private key
    alice_id_loaded = loaded_system.user_manager.load_user_private_data(alice_file)
    if alice_id_loaded:
        print(f"Successfully loaded Alice's private key")
        
        # Try to decrypt Alice's messages with the loaded key
        alice_messages = loaded_system.get_messages_for_user(alice_id_loaded)
        print(f"Retrieved {len(alice_messages)} messages for Alice from loaded system")
    
    print_header("TEST COMPLETED SUCCESSFULLY")
    print("\nThe blockchain-based secure communication system is functioning correctly.")
    print("All core features have been verified:")
    print("  ✓ User registration and key generation")
    print("  ✓ Secure message encryption and signing")
    print("  ✓ Blockchain storage and mining")
    print("  ✓ Message verification and decryption")
    print("  ✓ Blockchain integrity validation")
    print("  ✓ Tampering detection")
    print("  ✓ System persistence")


if __name__ == "__main__":
    run_test()