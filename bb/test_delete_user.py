#!/usr/bin/env python3
"""
Test script to verify the delete user functionality works correctly
"""

import os
import tempfile
import shutil
from message_system import MessageSystem, UserManager

def test_delete_user():
    """Test the delete user functionality"""
    print("Testing delete user functionality...")
    
    # Create a temporary directory for testing
    temp_dir = tempfile.mkdtemp()
    
    try:
        # Initialize the message system
        message_system = MessageSystem()
        user_manager = message_system.user_manager
        
        # Register some test users
        user1_id = user_manager.register_user("Alice")
        user2_id = user_manager.register_user("Bob")
        user3_id = user_manager.register_user("Charlie")
        
        print(f"Registered users: {user1_id}, {user2_id}, {user3_id}")
        
        # Verify users are registered
        print(f"Total users before deletion: {len(user_manager.public_directory)}")
        
        # Test deleting a non-existent user
        result = user_manager.delete_user("non-existent-id")
        print(f"Deleting non-existent user: {'Success' if result else 'Failed (expected)'}")
        
        # Test deleting an existing user
        result = user_manager.delete_user(user2_id)
        print(f"Deleting existing user Bob: {'Success' if result else 'Failed'}")
        
        # Verify user was deleted
        print(f"Total users after deletion: {len(user_manager.public_directory)}")
        print(f"User 2 still exists: {user2_id in user_manager.public_directory}")
        
        # Verify other users still exist
        print(f"User 1 still exists: {user1_id in user_manager.public_directory}")
        print(f"User 3 still exists: {user3_id in user_manager.public_directory}")
        
        # Test deleting the same user again
        result = user_manager.delete_user(user2_id)
        print(f"Deleting already deleted user: {'Success' if result else 'Failed (expected)'}")
        
        print("\nDelete user functionality test completed successfully!")
        
    finally:
        # Clean up temporary directory
        shutil.rmtree(temp_dir)

if __name__ == "__main__":
    test_delete_user()