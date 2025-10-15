"""
Blockchain Module for Secure Communication System

This module provides blockchain functionality for:
- Creating blocks to store encrypted messages
- Validating the blockchain integrity
- Adding new blocks to the chain
- Retrieving message history
"""

import time
import json
from crypto_module import CryptoModule


class Block:
    def __init__(self, index, timestamp, messages, previous_hash, difficulty=4):
        """Initialize a new block in the blockchain"""
        self.index = index
        self.timestamp = timestamp
        self.messages = messages  # List of encrypted messages
        self.previous_hash = previous_hash
        self.difficulty = difficulty
        self.nonce = 0
        self.hash = self.calculate_hash()
    
    def calculate_hash(self):
        """Calculate the hash of the block"""
        block_string = json.dumps({
            "index": self.index,
            "timestamp": self.timestamp,
            "messages": self.messages,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce
        }, sort_keys=True)
        return CryptoModule.hash_data(block_string)
    
    def mine_block(self):
        """Mine the block (find a hash with the required difficulty)"""
        target = "0" * self.difficulty
        
        while self.hash[:self.difficulty] != target:
            self.nonce += 1
            self.hash = self.calculate_hash()
        
        print(f"Block mined: {self.hash}")
        return self.hash
    
    def to_dict(self):
        """Convert block to dictionary for serialization"""
        return {
            "index": self.index,
            "timestamp": self.timestamp,
            "messages": self.messages,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce,
            "hash": self.hash
        }
    
    @classmethod
    def from_dict(cls, block_dict):
        """Create a block from a dictionary"""
        block = cls(
            block_dict["index"],
            block_dict["timestamp"],
            block_dict["messages"],
            block_dict["previous_hash"]
        )
        block.nonce = block_dict["nonce"]
        block.hash = block_dict["hash"]
        return block


class Blockchain:
    def __init__(self, difficulty=4):
        """Initialize a new blockchain"""
        self.chain = []
        self.difficulty = difficulty
        self.pending_messages = []
        
        # Create the genesis block
        self.create_genesis_block()
    
    def create_genesis_block(self):
        """Create the first block in the chain (genesis block)"""
        genesis_block = Block(0, time.time(), ["Genesis Block"], "0")
        genesis_block.mine_block()
        self.chain.append(genesis_block)
    
    def get_latest_block(self):
        """Get the most recent block in the chain"""
        return self.chain[-1]
    
    def add_message(self, message):
        """Add a message to the pending messages"""
        self.pending_messages.append(message)
        return len(self.pending_messages)
    
    def mine_pending_messages(self, miner_address=None):
        """Create a new block with all pending messages"""
        if not self.pending_messages:
            return False
        
        block = Block(
            len(self.chain),
            time.time(),
            self.pending_messages,
            self.get_latest_block().hash,
            self.difficulty
        )
        
        block.mine_block()
        self.chain.append(block)
        self.pending_messages = []
        
        return block
    
    def is_chain_valid(self):
        """Validate the integrity of the blockchain"""
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i-1]
            
            # Verify the current block's hash
            if current_block.hash != current_block.calculate_hash():
                print("Invalid hash")
                return False
            
            # Verify the previous hash reference
            if current_block.previous_hash != previous_block.hash:
                print("Invalid previous hash reference")
                return False
            
            # Verify the hash meets the difficulty requirement
            if current_block.hash[:self.difficulty] != "0" * self.difficulty:
                print("Hash doesn't meet difficulty requirement")
                return False
        
        return True
    
    def get_messages_for_user(self, user_id):
        """Get all messages intended for a specific user"""
        user_messages = []
        
        for block in self.chain:
            for message in block.messages:
                # Check if the message is a dictionary and has a recipient field
                if isinstance(message, dict) and "recipient_id" in message:
                    if message["recipient_id"] == user_id:
                        user_messages.append({
                            "block_index": block.index,
                            "timestamp": block.timestamp,
                            "message": message
                        })
        
        return user_messages
    
    def to_dict(self):
        """Convert blockchain to dictionary for serialization"""
        return {
            "chain": [block.to_dict() for block in self.chain],
            "difficulty": self.difficulty,
            "pending_messages": self.pending_messages
        }
    
    @classmethod
    def from_dict(cls, blockchain_dict):
        """Create a blockchain from a dictionary"""
        blockchain = cls(blockchain_dict["difficulty"])
        blockchain.chain = [Block.from_dict(block_dict) for block_dict in blockchain_dict["chain"]]
        blockchain.pending_messages = blockchain_dict["pending_messages"]
        return blockchain
    
    def save_to_file(self, filename):
        """Save the blockchain to a file"""
        with open(filename, 'w') as file:
            json.dump(self.to_dict(), file, indent=4)
    
    @classmethod
    def load_from_file(cls, filename):
        """Load a blockchain from a file"""
        with open(filename, 'r') as file:
            blockchain_dict = json.load(file)
        return cls.from_dict(blockchain_dict)