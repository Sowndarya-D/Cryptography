"""
Message Handling System for Secure Communication

This module provides functionality for:
- User management (registration, key storage)
- Secure message creation
- Message verification and decryption
- Integration with blockchain for message storage
"""

import json
import time
import uuid
from crypto_module import CryptoModule
from blockchain_module import Blockchain


class User:
    def __init__(self, user_id=None, name=None):
        """Initialize a new user"""
        self.user_id = user_id if user_id else str(uuid.uuid4())
        self.name = name
        self.keys = CryptoModule.generate_key_pair()
    
    def to_dict(self):
        """Convert user to dictionary for serialization"""
        return {
            "user_id": self.user_id,
            "name": self.name,
            "public_key": self.keys["public_key"]
        }
    
    def get_private_data(self):
        """Get sensitive user data including private key"""
        return {
            "user_id": self.user_id,
            "name": self.name,
            "keys": self.keys
        }


class UserManager:
    def __init__(self):
        """Initialize the user manager"""
        self.users = {}  # Dictionary of user_id -> User objects
        self.public_directory = {}  # Dictionary of user_id -> public information
        self.username_to_id = {}  # Dictionary of username -> user_id for quick lookup
    
    def register_user(self, name):
        """Register a new user and generate their keys"""
        # Check if username already exists
        if name in self.username_to_id:
            raise ValueError(f"Username '{name}' already exists")
        
        user = User(name=name)
        self.users[user.user_id] = user
        self.public_directory[user.user_id] = user.to_dict()
        self.username_to_id[name] = user.user_id
        return user.user_id
    
    def get_user(self, user_id):
        """Get a user by their ID"""
        return self.users.get(user_id)
    
    def get_public_key(self, user_id):
        """Get a user's public key"""
        user_data = self.public_directory.get(user_id)
        if user_data:
            return user_data["public_key"]
        return None
    
    def get_user_by_username(self, username):
        """Get a user by their username"""
        user_id = self.username_to_id.get(username)
        if user_id:
            return self.get_user(user_id)
        return None
    
    def get_user_id_by_username(self, username):
        """Get user ID by username"""
        return self.username_to_id.get(username)
    
    def save_users(self, filename):
        """Save user public directory to a file"""
        data = {
            "public_directory": self.public_directory,
            "username_to_id": self.username_to_id
        }
        with open(filename, 'w') as file:
            json.dump(data, file, indent=4)
    
    def load_users(self, filename):
        """Load user public directory from a file"""
        try:
            with open(filename, 'r') as file:
                data = json.load(file)
            
            # Handle both old format (just public_directory) and new format
            if isinstance(data, dict) and "public_directory" in data:
                self.public_directory = data["public_directory"]
                self.username_to_id = data.get("username_to_id", {})
            else:
                # Old format - just public_directory
                self.public_directory = data
                # Rebuild username_to_id from public_directory
                self.username_to_id = {}
                for user_id, user_data in self.public_directory.items():
                    self.username_to_id[user_data["name"]] = user_id
            
            return True
        except FileNotFoundError:
            return False
    
    def save_user_private_data(self, user_id, filename):
        """Save a user's private data to a file"""
        user = self.get_user(user_id)
        if user:
            with open(filename, 'w') as file:
                json.dump(user.get_private_data(), file, indent=4)
            return True
        return False
    
    def load_user_private_data(self, filename):
        """Load a user's private data from a file"""
        try:
            with open(filename, 'r') as file:
                user_data = json.load(file)
            
            user = User(user_id=user_data["user_id"], name=user_data["name"])
            user.keys = user_data["keys"]
            self.users[user.user_id] = user
            
            # Make sure the user is also in the public directory
            if user.user_id not in self.public_directory:
                self.public_directory[user.user_id] = user.to_dict()
            
            return user.user_id
        except FileNotFoundError:
            return None
    
    def delete_user(self, user_id):
        """Delete a user from the system"""
        if user_id in self.users:
            user = self.users[user_id]
            username = user.name
            
            # Remove from all data structures
            del self.users[user_id]
            if user_id in self.public_directory:
                del self.public_directory[user_id]
            if username in self.username_to_id:
                del self.username_to_id[username]
            return True
        return False


class MessageSystem:
    def __init__(self, blockchain=None, user_manager=None):
        """Initialize the message system"""
        self.blockchain = blockchain if blockchain else Blockchain()
        self.user_manager = user_manager if user_manager else UserManager()
    
    def create_message(self, sender_id, recipient_id, content):
        """Create an encrypted and signed message"""
        sender = self.user_manager.get_user(sender_id)
        recipient_public_key = self.user_manager.get_public_key(recipient_id)
        
        if not sender or not recipient_public_key:
            return None
        
        # Create a message object
        message_id = str(uuid.uuid4())
        timestamp = time.time()
        
        # Create a message payload
        message_payload = {
            "message_id": message_id,
            "sender_id": sender_id,
            "timestamp": timestamp,
            "content": content
        }
        
        # Convert to JSON string
        message_json = json.dumps(message_payload)
        
        # Encrypt the message with the recipient's public key
        encrypted_data = CryptoModule.asymmetric_encrypt(message_json, recipient_public_key)
        
        # Sign the encrypted message with the sender's private key
        signature = CryptoModule.sign_message(
            encrypted_data["encrypted_message"], 
            sender.keys["private_key"]
        )
        
        # Create the final message object
        final_message = {
            "message_id": message_id,
            "sender_id": sender_id,
            "recipient_id": recipient_id,
            "timestamp": timestamp,
            "encrypted_data": encrypted_data,
            "signature": signature
        }
        
        # Add the message to the blockchain
        self.blockchain.add_message(final_message)
        
        return message_id
    
    def verify_and_decrypt_message(self, message, recipient_id):
        """Verify and decrypt a message"""
        recipient = self.user_manager.get_user(recipient_id)
        sender_public_key = self.user_manager.get_public_key(message["sender_id"])
        
        if not recipient or not sender_public_key:
            return None
        
        # Verify the signature
        is_signature_valid = CryptoModule.verify_signature(
            message["encrypted_data"]["encrypted_message"],
            message["signature"],
            sender_public_key
        )
        
        if not is_signature_valid:
            return {
                "message_id": message["message_id"],
                "valid": False,
                "error": "Invalid signature"
            }
        
        # Decrypt the message
        try:
            decrypted_json = CryptoModule.asymmetric_decrypt(
                message["encrypted_data"],
                recipient.keys["private_key"]
            )
            
            # Parse the JSON
            message_payload = json.loads(decrypted_json)
            
            return {
                "message_id": message["message_id"],
                "valid": True,
                "sender_id": message["sender_id"],
                "timestamp": message["timestamp"],
                "content": message_payload["content"]
            }
        except Exception as e:
            return {
                "message_id": message["message_id"],
                "valid": False,
                "error": str(e)
            }
    
    def get_messages_for_user(self, user_id):
        """Get all messages for a specific user"""
        messages = self.blockchain.get_messages_for_user(user_id)
        
        decrypted_messages = []
        for message_data in messages:
            message = message_data["message"]
            decrypted = self.verify_and_decrypt_message(message, user_id)
            if decrypted and decrypted["valid"]:
                decrypted["block_index"] = message_data["block_index"]
                decrypted["block_timestamp"] = message_data["timestamp"]
                decrypted_messages.append(decrypted)
        
        return decrypted_messages
    
    def mine_pending_messages(self):
        """Mine pending messages into a new block"""
        return self.blockchain.mine_pending_messages()
    
    def save_state(self, blockchain_file, users_file):
        """Save the current state of the system"""
        self.blockchain.save_to_file(blockchain_file)
        self.user_manager.save_users(users_file)
    
    @classmethod
    def load_state(cls, blockchain_file, users_file):
        """Load the system state from files"""
        try:
            blockchain = Blockchain.load_from_file(blockchain_file)
            user_manager = UserManager()
            user_manager.load_users(users_file)
            
            return cls(blockchain, user_manager)
        except FileNotFoundError:
            return cls()