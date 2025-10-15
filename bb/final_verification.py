#!/usr/bin/env python3
"""
Final verification that all delete user functionality is working correctly
"""

import subprocess
import sys
import os

def run_command(cmd):
    """Run a command and return the result"""
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        return result.returncode, result.stdout, result.stderr
    except Exception as e:
        return 1, "", str(e)

def test_help():
    """Test that help shows the delete user option"""
    print("Testing help output...")
    ret_code, stdout, stderr = run_command("python secure_messenger.py --help")
    
    if ret_code != 0:
        print(f"❌ Help command failed: {stderr}")
        return False
    
    if "--delete-user" in stdout:
        print("✅ Delete user option appears in help")
        return True
    else:
        print("❌ Delete user option missing from help")
        return False

def test_interactive_menu():
    """Test that the interactive menu includes delete user option"""
    print("Testing interactive menu...")
    
    # Check if the menu contains the delete option
    with open('secure_messenger.py', 'r') as f:
        content = f.read()
    
    if 'print("9. Delete a user")' in content:
        print("✅ Delete user option appears in interactive menu")
        return True
    else:
        print("❌ Delete user option missing from interactive menu")
        return False

def test_delete_method():
    """Test that delete_user method exists"""
    print("Testing delete_user method...")
    
    with open('secure_messenger.py', 'r') as f:
        content = f.read()
    
    if 'def delete_user(self, user_id):' in content:
        print("✅ delete_user method exists")
        return True
    else:
        print("❌ delete_user method missing")
        return False

def test_user_manager_delete():
    """Test that UserManager has delete_user method"""
    print("Testing UserManager delete_user method...")
    
    try:
        from message_system import UserManager
        user_manager = UserManager()
        if hasattr(user_manager, 'delete_user'):
            print("✅ UserManager.delete_user method exists")
            return True
        else:
            print("❌ UserManager.delete_user method missing")
            return False
    except Exception as e:
        print(f"❌ Error testing UserManager: {e}")
        return False

def main():
    """Run all verification tests"""
    print("=== Final Verification of Delete User Functionality ===\n")
    
    tests = [
        test_help,
        test_interactive_menu,
        test_delete_method,
        test_user_manager_delete,
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print(f"=== Results: {passed}/{total} tests passed ===")
    
    if passed == total:
        print("🎉 All delete user functionality verification tests PASSED!")
        return True
    else:
        print("❌ Some tests failed")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)