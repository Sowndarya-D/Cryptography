# Blockchain and Cryptography based Communication System

A secure communication system that leverages blockchain technology for message integrity and cryptography for end-to-end encryption. This system ensures secure, tamper-proof messaging with non-repudiation capabilities.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [System Architecture](#system-architecture)
- [Installation](#installation)
- [Usage](#usage)
  - [Command Line Interface](#command-line-interface)
  - [Interactive Mode](#interactive-mode)
  - [API Usage](#api-usage)
- [Security Considerations](#security-considerations)
- [Testing](#testing)
- [Technical Details](#technical-details)
- [Future Enhancements](#future-enhancements)

## Overview

This system provides a secure communication platform where messages are encrypted end-to-end and stored on a blockchain to ensure integrity and non-repudiation. It combines modern cryptographic techniques with blockchain technology to create a secure messaging environment.

## Features

- **End-to-End Encryption**: All messages are encrypted using RSA and AES algorithms
- **Digital Signatures**: Messages are signed to ensure authenticity and non-repudiation
- **Blockchain Storage**: Messages are stored in a tamper-proof blockchain
- **User Management**: Secure key generation and management for users
- **Message Verification**: Cryptographic verification of message integrity and authenticity
- **Tamper Detection**: Any modification to the blockchain is immediately detected
- **Persistence**: System state can be saved and loaded

## System Architecture

The system consists of three main modules:

1. **Cryptography Module (`crypto_module.py`)**: Handles all cryptographic operations
   - Key generation (RSA)
   - Asymmetric encryption/decryption
   - Symmetric encryption/decryption (AES)
   - Digital signatures
   - Hashing (SHA-256)

2. **Blockchain Module (`blockchain_module.py`)**: Manages the blockchain
   - Block creation and mining
   - Chain validation
   - Message storage
   - Consensus mechanism

3. **Message System (`message_system.py`)**: Coordinates the overall system
   - User management
   - Message creation and encryption
   - Message verification and decryption
   - Integration with blockchain

## Installation

### Prerequisites

- Python 3.8 or higher
- Required Python packages:
  - cryptography

### Setup

1. Clone the repository:
   ```
   git clone https://github.com/yourusername/secure-blockchain-messenger.git
   cd secure-blockchain-messenger
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the test script to verify the installation:
   ```
   python test_secure_messenger.py
   ```

## Usage

### Command Line Interface

The system provides a command-line interface for all operations:

```
python secure_messenger.py [options]
```

Options:
- `--register NAME`: Register a new user with the given name
- `--login FILE`: Login with the specified user file
- `--list-users`: List all registered users
- `--send RECIPIENT_ID MESSAGE`: Send a message to a user
- `--mine`: Mine pending messages into a new block
- `--view-messages`: View messages for the current user
- `--verify`: Verify blockchain integrity
- `--stats`: Show blockchain statistics
- `--interactive`: Run in interactive mode

### Interactive Mode

For a more user-friendly experience, run the application in interactive mode:

```
python secure_messenger.py --interactive
```

This provides a menu-driven interface with the following options:

1. Register new user
2. Login with user file
3. List registered users
4. Send message
5. Mine pending messages
6. View my messages
7. Verify blockchain integrity
8. Show blockchain statistics
9. Delete a user
   10. Save system state
0. Exit

### API Usage

You can also use the system programmatically:

```python
from message_system import MessageSystem

# Initialize the system
message_system = MessageSystem()

# Register users
alice_id = message_system.user_manager.register_user("Alice")
bob_id = message_system.user_manager.register_user("Bob")

# Save user private keys
message_system.user_manager.save_user_private_data(alice_id, "alice.json")
message_system.user_manager.save_user_private_data(bob_id, "bob.json")

# Send a message
message_id = message_system.create_message(
    alice_id, bob_id, "Hello Bob! This is a secure message."
)

# Mine the message into a block
block = message_system.mine_pending_messages()

# Get messages for a user
bob_messages = message_system.get_messages_for_user(bob_id)

# Verify blockchain integrity
is_valid = message_system.blockchain.is_chain_valid()
```

## Security Considerations

1. **Private Key Management**: Private keys are stored in JSON files. In a production environment, these should be encrypted with a password and stored securely.

2. **Blockchain Security**: The current implementation uses a simple proof-of-work consensus mechanism. For production use, a more robust consensus algorithm would be recommended.

3. **Network Security**: This implementation does not include network communication. In a distributed environment, all network communications should be encrypted.

4. **Key Rotation**: The system does not currently support key rotation. For long-term security, keys should be rotated periodically.

5. **Backup and Recovery**: Users should back up their private key files. If a private key is lost, all messages for that user become unrecoverable.

## Testing

Run the test script to verify the system's functionality:

```
python test_secure_messenger.py
```

This script demonstrates:
- User registration and key generation
- Secure message encryption and signing
- Blockchain storage and mining
- Message verification and decryption
- Blockchain integrity validation
- Tampering detection
- System persistence

## Technical Details

### Cryptographic Algorithms

- **Asymmetric Encryption**: RSA with 2048-bit keys
- **Symmetric Encryption**: AES-256 in CFB mode
- **Digital Signatures**: RSA-PSS with SHA-256
- **Hashing**: SHA-256

### Blockchain Structure

Each block contains:
- Block index
- Timestamp
- List of encrypted messages
- Previous block's hash
- Nonce (for proof-of-work)
- Current block's hash

### Message Format

Encrypted messages contain:
- Message ID
- Sender ID
- Recipient ID
- Timestamp
- Encrypted data (AES key encrypted with RSA, IV, and message encrypted with AES)
- Digital signature

## Future Enhancements

1. **Distributed Network**: Implement peer-to-peer networking for a truly distributed system
2. **Advanced Consensus**: Replace simple proof-of-work with a more efficient consensus algorithm
3. **Group Messaging**: Support for secure group communications
4. **Message Attachments**: Allow secure file attachments
5. **Web Interface**: Develop a web-based user interface
6. **Mobile App**: Create mobile applications for iOS and Android
7. **Key Rotation**: Implement secure key rotation mechanisms
8. **Password Protection**: Add password protection for private keys
9. **Message Expiration**: Support for self-destructing messages
10. **Read Receipts**: Cryptographically verifiable read receipts

## License

This project is licensed under the MIT License - see the LICENSE file for details.