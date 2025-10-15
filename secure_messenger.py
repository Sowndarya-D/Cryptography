"""
Secure Messenger - Command Line Interface

This script provides a command-line interface for the blockchain-based secure communication system.
It allows users to:
- Register new accounts
- Log in with existing accounts
- Send encrypted messages
- View message history
- Verify blockchain integrity
"""

import os
import sys
import json
import time
import argparse
from message_system import MessageSystem, User, UserManager
from blockchain_module import Blockchain
from crypto_module import CryptoModule


class SecureMessengerCLI:
    def __init__(self):
        """Initialize the CLI application"""
        self.data_dir = "data"
        self.blockchain_file = os.path.join(self.data_dir, "blockchain.json")
        self.users_file = os.path.join(self.data_dir, "users.json")
        self.current_user_id = None
        self.current_user_file = None
        
        # Create data directory if it doesn't exist
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
        
        # Load or create the message system
        if os.path.exists(self.blockchain_file) and os.path.exists(self.users_file):
            self.message_system = MessageSystem.load_state(self.blockchain_file, self.users_file)
            print("System state loaded successfully.")
        else:
            self.message_system = MessageSystem()
            print("New system state created.")
    
    def save_state(self):
        """Save the current system state"""
        self.message_system.save_state(self.blockchain_file, self.users_file)
        print("System state saved successfully.")
    
    def register_user(self, username):
        """Register a new user"""
        try:
            user_id = self.message_system.user_manager.register_user(username)
            user_file = os.path.join(self.data_dir, f"user_{username}.json")
            self.message_system.user_manager.save_user_private_data(user_id, user_file)
            print(f"User '{username}' registered successfully. Your user ID is: {user_id}")
            print(f"Your private key has been saved to: {user_file}")
            print("IMPORTANT: Keep this file secure and do not share it with anyone!")
            return user_id
        except ValueError as e:
            print(f"Error: {e}")
            return None
    
    def login_user_by_username(self, username):
        """Log in with a username"""
        user = self.message_system.user_manager.get_user_by_username(username)
        if not user:
            print(f"Error: User '{username}' does not exist.")
            return False
        
        # Try to load the user's private data file
        user_file = os.path.join(self.data_dir, f"user_{username}.json")
        if not os.path.exists(user_file):
            print(f"Error: User file for '{username}' not found at {user_file}")
            print("Please ensure the user file exists in the data directory.")
            return False
        
        user_id = self.message_system.user_manager.load_user_private_data(user_file)
        if user_id:
            self.current_user_id = user_id
            self.current_user_file = user_file
            print(f"Logged in as {user.name} (ID: {user_id})")
            return True
        else:
            print("Error: Failed to load user data.")
            return False
    
    def login_user(self, user_file):
        """Log in with a user file (backward compatibility)"""
        if not os.path.exists(user_file):
            print(f"Error: User file {user_file} does not exist.")
            return False
        
        user_id = self.message_system.user_manager.load_user_private_data(user_file)
        if user_id:
            self.current_user_id = user_id
            self.current_user_file = user_file
            user = self.message_system.user_manager.get_user(user_id)
            print(f"Logged in as {user.name} (ID: {user_id})")
            return True
        else:
            print("Error: Failed to load user data.")
            return False
    
    def list_users(self):
        """List all registered users"""
        print("\nRegistered Users:")
        print("-" * 50)
        print(f"{'User ID':<40} | {'Name':<20}")
        print("-" * 50)
        
        for user_id, user_data in self.message_system.user_manager.public_directory.items():
            print(f"{user_id:<40} | {user_data['name']:<20}")
    
    def send_message_by_username(self, recipient_username, content):
        """Send a message to another user by username"""
        if not self.current_user_id:
            print("Error: You must be logged in to send messages.")
            return
        
        recipient = self.message_system.user_manager.get_user_by_username(recipient_username)
        if not recipient:
            print(f"Error: Recipient '{recipient_username}' does not exist.")
            return
        
        message_id = self.message_system.create_message(self.current_user_id, recipient.user_id, content)
        if message_id:
            print(f"Message sent to '{recipient_username}' successfully. Message ID: {message_id}")
            print("Message added to pending messages. Mining required to add to blockchain.")
        else:
            print("Error: Failed to send message.")
    
    def send_message(self, recipient_id, content):
        """Send a message to another user (backward compatibility)"""
        if not self.current_user_id:
            print("Error: You must be logged in to send messages.")
            return
        
        if recipient_id not in self.message_system.user_manager.public_directory:
            print(f"Error: Recipient with ID {recipient_id} does not exist.")
            return
        
        message_id = self.message_system.create_message(self.current_user_id, recipient_id, content)
        if message_id:
            print(f"Message sent successfully. Message ID: {message_id}")
            print("Message added to pending messages. Mining required to add to blockchain.")
        else:
            print("Error: Failed to send message.")
    
    def mine_messages(self):
        """Mine pending messages into a new block"""
        print("Mining pending messages...")
        start_time = time.time()
        block = self.message_system.mine_pending_messages()
        end_time = time.time()
        
        if block:
            print(f"Block mined successfully in {end_time - start_time:.2f} seconds.")
            print(f"Block index: {block.index}")
            print(f"Block hash: {block.hash}")
            print(f"Messages in block: {len(block.messages)}")
            return True
        else:
            print("No pending messages to mine.")
            return False
    
    def view_messages(self):
        """View messages for the current user"""
        if not self.current_user_id:
            print("Error: You must be logged in to view messages.")
            return
        
        messages = self.message_system.get_messages_for_user(self.current_user_id)
        
        if not messages:
            print("No messages found.")
            return
        
        print("\nYour Messages:")
        print("-" * 80)
        
        for msg in sorted(messages, key=lambda x: x["timestamp"]):
            sender_name = self.message_system.user_manager.public_directory[msg["sender_id"]]["name"]
            print(f"From: {sender_name} (ID: {msg['sender_id']})")
            print(f"Time: {time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(msg['timestamp']))}")
            print(f"Block: {msg['block_index']}")
            print(f"Message: {msg['content']}")
            print("-" * 80)
    
    def verify_blockchain(self):
        """Verify the integrity of the blockchain"""
        print("Verifying blockchain integrity...")
        start_time = time.time()
        is_valid = self.message_system.blockchain.is_chain_valid()
        end_time = time.time()
        
        if is_valid:
            print(f"Blockchain integrity verified in {end_time - start_time:.2f} seconds.")
            print(f"Chain length: {len(self.message_system.blockchain.chain)} blocks")
        else:
            print("ERROR: Blockchain integrity verification failed!")
            print("The blockchain may have been tampered with.")
    
    def show_blockchain_stats(self):
        """Show statistics about the blockchain"""
        chain = self.message_system.blockchain.chain
        
        print("\nBlockchain Statistics:")
        print("-" * 50)
        print(f"Chain length: {len(chain)} blocks")
        print(f"Genesis block timestamp: {time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(chain[0].timestamp))}")
        print(f"Latest block timestamp: {time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(chain[-1].timestamp))}")
        
        total_messages = sum(len(block.messages) for block in chain)
        print(f"Total messages in blockchain: {total_messages}")
        
        if len(chain) > 1:
            avg_block_time = (chain[-1].timestamp - chain[0].timestamp) / (len(chain) - 1)
            print(f"Average block time: {avg_block_time:.2f} seconds")
        
        pending_count = len(self.message_system.blockchain.pending_messages)
        print(f"Pending messages: {pending_count}")
    
    def delete_user(self, username):
        """Delete a user from the system by username"""
        user_id = self.message_system.user_manager.get_user_id_by_username(username)
        if not user_id:
            print(f"Error: User '{username}' does not exist.")
            return False
        
        # Confirm deletion
        confirm = input(f"Are you sure you want to delete user '{username}'? This action cannot be undone. (y/N): ")
        if confirm.lower() != 'y':
            print("User deletion cancelled.")
            return False
        
        # Delete user
        success = self.message_system.user_manager.delete_user(user_id)
        if success:
            # Remove user file if it exists
            user_file = os.path.join(self.data_dir, f"user_{username}.json")
            if os.path.exists(user_file):
                os.remove(user_file)
                print(f"User file {user_file} removed.")
            
            # Logout if this was the current user
            if self.current_user_id == user_id:
                self.current_user_id = None
                self.current_user_file = None
                print("You have been logged out as the deleted user.")
            
            print(f"User '{username}' deleted successfully.")
            return True
        else:
            print("Error: Failed to delete user.")
            return False
    
    def delete_user_by_id(self, user_id):
        """Delete a user from the system by user ID (backward compatibility)"""
        if user_id not in self.message_system.user_manager.public_directory:
            print(f"Error: User with ID {user_id} does not exist.")
            return False
        
        # Get username for confirmation
        username = self.message_system.user_manager.public_directory[user_id]["name"]
        return self.delete_user(username)
    
    def interactive_mode(self):
        """Run the application in interactive mode"""
        print("\nSecure Messenger - Blockchain-based Encrypted Communication")
        print("=" * 60)
        
        while True:
            print("\nOptions:")
            print("1. Register new user")
            print("2. Login with username")
            print("3. List registered users")
            print("4. Send message")
            print("5. Mine pending messages")
            print("6. View my messages")
            print("7. Verify blockchain integrity")
            print("8. Show blockchain statistics")
            print("9. Delete a user")
            print("10. Save system state")
            print("0. Exit")
            
            choice = input("\nEnter your choice (0-10): ")
            
            if choice == "1":
                username = input("Enter your username: ")
                self.register_user(username)
                self.save_state()
            
            elif choice == "2":
                username = input("Enter your username: ")
                self.login_user_by_username(username)
            
            elif choice == "3":
                self.list_users()
            
            elif choice == "4":
                if not self.current_user_id:
                    print("Error: You must be logged in to send messages.")
                    continue
                
                self.list_users()
                recipient_username = input("Enter recipient username: ")
                content = input("Enter message content: ")
                self.send_message_by_username(recipient_username, content)
            
            elif choice == "5":
                self.mine_messages()
                self.save_state()
            
            elif choice == "6":
                self.view_messages()
            
            elif choice == "7":
                self.verify_blockchain()
            
            elif choice == "8":
                self.show_blockchain_stats()
            
            elif choice == "9":
                if not self.current_user_id:
                    print("Error: You must be logged in to delete users.")
                    continue
                
                self.list_users()
                username = input("Enter username to delete: ")
                self.delete_user(username)
                self.save_state()
            
            elif choice == "10":
                self.save_state()
            
            elif choice == "0":
                print("Saving system state before exit...")
                self.save_state()
                print("Goodbye!")
                break
            
            else:
                print("Invalid choice. Please try again.")


def main():
    """Main entry point for the application"""
    parser = argparse.ArgumentParser(description="Secure Messenger - Blockchain-based Encrypted Communication")
    parser.add_argument("--register", help="Register a new user with the given name")
    parser.add_argument("--login", help="Login with the specified username")
    parser.add_argument("--list-users", action="store_true", help="List all registered users")
    parser.add_argument("--send", nargs=2, metavar=("RECIPIENT_USERNAME", "MESSAGE"), help="Send a message to a user")
    parser.add_argument("--mine", action="store_true", help="Mine pending messages into a new block")
    parser.add_argument("--view-messages", action="store_true", help="View messages for the current user")
    parser.add_argument("--verify", action="store_true", help="Verify blockchain integrity")
    parser.add_argument("--stats", action="store_true", help="Show blockchain statistics")
    parser.add_argument("--interactive", action="store_true", help="Run in interactive mode")
    parser.add_argument("--delete-user", metavar="USERNAME", help="Delete a user by username")
    
    args = parser.parse_args()
    
    app = SecureMessengerCLI()
    
    # If no arguments provided, default to interactive mode
    if len(sys.argv) == 1:
        args.interactive = True
    
    if args.register:
        app.register_user(args.register)
        app.save_state()
    
    if args.login:
        app.login_user_by_username(args.login)
    
    if args.list_users:
        app.list_users()
    
    if args.send and app.current_user_id:
        app.send_message_by_username(args.send[0], args.send[1])
    
    if args.mine:
        app.mine_messages()
        app.save_state()
    
    if args.view_messages:
        app.view_messages()
    
    if args.verify:
        app.verify_blockchain()
    
    if args.stats:
        app.show_blockchain_stats()
    
    if args.delete_user and app.current_user_id:
        app.delete_user(args.delete_user)
        app.save_state()
    
    if args.interactive:
        app.interactive_mode()


if __name__ == "__main__":
    main()