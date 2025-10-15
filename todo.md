# Task: Change code to accept username instead of user path

## Analysis
- [x] Examine current code structure
- [x] Identify where user path is used instead of username
- [x] Understand how users are currently identified

## Current Issues Identified
- [x] Current system uses user_id (UUID) for identification
- [x] User files are stored with user_id in filename (user_{user_id}.json)
- [x] Users are displayed with both ID and name, but operations require ID
- [x] Need to allow username-based operations instead of file paths or UUIDs

## Required Changes
### 1. Update SecureMessengerCLI class
- [x] Modify login_user method to accept username instead of file path
- [x] Add method to find user by username
- [x] Update interactive mode prompts

### 2. Update argument parsing
- [x] Change --login argument to accept username instead of file path
- [x] Update --delete-user argument to accept username instead of user_id

### 3. Update user management
- [x] Ensure usernames are unique
- [x] Add username-based lookup methods
- [x] Update user file naming to use username instead of UUID

### 4. Update demo and test scripts
- [x] Update demo_delete_user.py to use usernames
- [x] Update test_delete_user.py to use usernames

### 5. Update documentation
- [x] Update README.md to reflect username-based usage
- [x] Update help text in CLI arguments

## Implementation Plan
1. ✓ Start with secure_messenger.py (main CLI interface)
2. ✓ Update message_system.py (user management)
3. ✓ Update demo and test scripts
4. ✓ Update documentation