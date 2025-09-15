#!/bin/bash

echo "=== Testing Shell Emulator Configuration ==="

echo "1. Testing without parameters:"
python3 shell_emulator.py --startup-script test_startup.sh

echo -e "\n2. Testing with VFS path:"
python3 shell_emulator.py --vfs-path /path/to/vfs.zip --startup-script test_startup.sh

echo -e "\n3. Testing with both parameters:"
python3 shell_emulator.py --vfs-path /custom/vfs.zip --startup-script test_startup.sh
