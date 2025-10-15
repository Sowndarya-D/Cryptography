#!/usr/bin/env python3

import re

# Read the current file
with open('secure_messenger.py', 'r') as f:
    content = f.read()

# Fix indentation issues in the interactive mode
lines = content.split('\n')
fixed_lines = []
i = 0

while i < len(lines):
    line = lines[i]
    
    # Fix the interactive mode indentation
    if 'elif choice == "8":' in line:
        fixed_lines.append(line)
        i += 1
        if i < len(lines):
            fixed_lines.append(lines[i])  # self.show_blockchain_stats()
            i += 1
        
        # Skip empty line
        while i < len(lines) and lines[i].strip() == '':
            fixed_lines.append(lines[i])
            i += 1
        
        # Add the delete user option
        if i < len(lines) and 'elif choice == "9":' in lines[i]:
            fixed_lines.append('            elif choice == "9":')
            i += 1
            
            # Add the delete user logic with proper indentation
            delete_code = [
                '                if not self.current_user_id:',
                '                    print("Error: You must be logged in to delete users.")',
                '                    continue',
                '                ',
                '                self.list_users()',
                '                user_id = input("Enter user ID to delete: ")',
                '                self.delete_user(user_id)',
                '                self.save_state()',
                '            ',
                '            elif choice == "10":',
                '                self.save_state()',
                '            '
            ]
            fixed_lines.extend(delete_code)
            
            # Skip the original malformed lines
            while i < len(lines) and 'elif choice == "10":' not in lines[i] and 'elif choice == "0":' not in lines[i]:
                i += 1
            continue
    
    fixed_lines.append(line)
    i += 1

# Write back the fixed content
with open('secure_messenger.py', 'w') as f:
    f.write('\n'.join(fixed_lines))

print("Fixed indentation issues")