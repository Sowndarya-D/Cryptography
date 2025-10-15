"""
Cryptography Module for Secure Communication System

This module provides cryptographic functions for:
- Key generation (RSA)
- Asymmetric encryption/decryption
- Symmetric encryption/decryption (AES)
- Digital signatures
- Hashing (SHA-256)
"""

import os
import base64
import hashlib
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.exceptions import InvalidSignature


class CryptoModule:
    @staticmethod
    def generate_key_pair():
        """Generate an RSA key pair for asymmetric encryption"""
        private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048
        )
        public_key = private_key.public_key()
        
        # Serialize keys for storage/transmission
        private_pem = private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        )
        
        public_pem = public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )
        
        return {
            'private_key': private_pem.decode('utf-8'),
            'public_key': public_pem.decode('utf-8')
        }
    
    @staticmethod
    def load_private_key(private_key_pem):
        """Load a private key from PEM format"""
        return serialization.load_pem_private_key(
            private_key_pem.encode('utf-8'),
            password=None
        )
    
    @staticmethod
    def load_public_key(public_key_pem):
        """Load a public key from PEM format"""
        return serialization.load_pem_public_key(
            public_key_pem.encode('utf-8')
        )
    
    @staticmethod
    def asymmetric_encrypt(message, public_key_pem):
        """Encrypt a message using RSA public key"""
        public_key = CryptoModule.load_public_key(public_key_pem)
        
        # RSA can only encrypt small amounts of data, so we'll use it to encrypt an AES key
        # Generate a random AES key
        aes_key = os.urandom(32)  # 256-bit key
        
        # Encrypt the AES key with RSA
        encrypted_aes_key = public_key.encrypt(
            aes_key,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )
        
        # Generate a random IV for AES
        iv = os.urandom(16)
        
        # Encrypt the message with AES
        cipher = Cipher(algorithms.AES(aes_key), modes.CFB(iv))
        encryptor = cipher.encryptor()
        encrypted_message = encryptor.update(message.encode('utf-8')) + encryptor.finalize()
        
        # Combine the encrypted AES key, IV, and encrypted message
        result = {
            'encrypted_aes_key': base64.b64encode(encrypted_aes_key).decode('utf-8'),
            'iv': base64.b64encode(iv).decode('utf-8'),
            'encrypted_message': base64.b64encode(encrypted_message).decode('utf-8')
        }
        
        return result
    
    @staticmethod
    def asymmetric_decrypt(encrypted_data, private_key_pem):
        """Decrypt a message using RSA private key"""
        private_key = CryptoModule.load_private_key(private_key_pem)
        
        # Decode the components
        encrypted_aes_key = base64.b64decode(encrypted_data['encrypted_aes_key'])
        iv = base64.b64decode(encrypted_data['iv'])
        encrypted_message = base64.b64decode(encrypted_data['encrypted_message'])
        
        # Decrypt the AES key with RSA
        aes_key = private_key.decrypt(
            encrypted_aes_key,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )
        
        # Decrypt the message with AES
        cipher = Cipher(algorithms.AES(aes_key), modes.CFB(iv))
        decryptor = cipher.decryptor()
        decrypted_message = decryptor.update(encrypted_message) + decryptor.finalize()
        
        return decrypted_message.decode('utf-8')
    
    @staticmethod
    def sign_message(message, private_key_pem):
        """Sign a message using a private key"""
        private_key = CryptoModule.load_private_key(private_key_pem)
        
        # Create a signature
        signature = private_key.sign(
            message.encode('utf-8'),
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        
        return base64.b64encode(signature).decode('utf-8')
    
    @staticmethod
    def verify_signature(message, signature, public_key_pem):
        """Verify a signature using a public key"""
        public_key = CryptoModule.load_public_key(public_key_pem)
        signature_bytes = base64.b64decode(signature)
        
        try:
            public_key.verify(
                signature_bytes,
                message.encode('utf-8'),
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH
                ),
                hashes.SHA256()
            )
            return True
        except InvalidSignature:
            return False
    
    @staticmethod
    def hash_data(data):
        """Create a SHA-256 hash of the data"""
        if isinstance(data, str):
            data = data.encode('utf-8')
        return hashlib.sha256(data).hexdigest()
    
    @staticmethod
    def symmetric_encrypt(message, key=None):
        """Encrypt a message using AES symmetric encryption"""
        if key is None:
            key = os.urandom(32)  # 256-bit key
        else:
            key = base64.b64decode(key)
            
        iv = os.urandom(16)
        cipher = Cipher(algorithms.AES(key), modes.CFB(iv))
        encryptor = cipher.encryptor()
        encrypted_message = encryptor.update(message.encode('utf-8')) + encryptor.finalize()
        
        return {
            'key': base64.b64encode(key).decode('utf-8'),
            'iv': base64.b64encode(iv).decode('utf-8'),
            'encrypted_message': base64.b64encode(encrypted_message).decode('utf-8')
        }
    
    @staticmethod
    def symmetric_decrypt(encrypted_data):
        """Decrypt a message using AES symmetric encryption"""
        key = base64.b64decode(encrypted_data['key'])
        iv = base64.b64decode(encrypted_data['iv'])
        encrypted_message = base64.b64decode(encrypted_data['encrypted_message'])
        
        cipher = Cipher(algorithms.AES(key), modes.CFB(iv))
        decryptor = cipher.decryptor()
        decrypted_message = decryptor.update(encrypted_message) + decryptor.finalize()
        
        return decrypted_message.decode('utf-8')