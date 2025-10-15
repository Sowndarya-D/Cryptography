#!/usr/bin/env python3
"""
Demo script showing the delete user functionality in action using usernames
"""

import os
import tempfile
import shutil
import sys
from message_system import MessageSystem

def demo_delete_user():
    """Demonstrate the delete user functionality using usernames"""
    print("=== Delete User Functionality Demo (Username-based) ===\n")
    
    # Create a temporary directory for testing
    temp_dir = tempfile.mkdtemp()
    original_cwd = os.getcwd()
    
    try:
        os.chdir(temp_dir)
        
        # Initialize the message system
        message_system = MessageSystem()
        
        # Register some test users
        print("1. Registering test users...")
        alice_id = message_system.user_manager.register_user("Alice")
        bob_id = message_system.user_manager.register_user("Bob")
        charlie_id = message_system.user_manager.register_user("Charlie")
        
        print(f"   Registered: Alice ({alice_id})")
        print(f"   Registered: Bob ({bob_id})")
        print(f"   Registered: Charlie ({charlie_id})")
        
        print(f"\n2. Total users: {len(message_system.user_manager.public_directory)}")
        
        # List all users
        print("\n3. Current users:")
        for uid, user_data in message_system.user_manager.public_directory.items():
            print(f"   - {user_data['name']} ({uid})")
        
        # Delete a user by username
        print(f"\n4. Deleting user 'Bob'...")
        success = message_system.user_manager.delete_user(bob_id)
        if success:
            print("   ✓ User deleted successfully")
        else:
            print("   ✗ Failed to delete user")
        
        print(f"\n5. Total users after deletion: {len(message_system.user_manager.public_directory)}")
        
        # List remaining users
        print("\n6. Remaining users:")
        for uid, user_data in message_system.user_manager.public_directory.items():
            print(f"   - {user_data['name']} ({uid})")
        
        # Try to delete non-existent user by username lookup
        print("\n7. Attempting to delete non-existent user 'David'...")
        david_id = message_system.user_manager.get_user_id_by_username("David")
        if david_id:
            success = message_system.user_manager.delete_user(david_id)
        else:
            success = False
            print("   ✓ Correctly failed to delete non-existent user")
        
        # Try to register duplicate username
        print("\n8. Attempting to register duplicate username 'Alice'...")
        try:
            message_system.user_manager.register_user("Alice")
            print("   ✗ Failed to prevent duplicate username")
        except ValueError as e:
            print(f"   ✓ Correctly prevented duplicate username: {e}")
        
        print("\n=== Delete User Demo Complete ===")
        
    finally:
        os.chdir(original_cwd)
        shutil.rmtree(temp_dir)

if __name__ == "__main__":
    demo_delete_user()