#!/bin/bash

echo "=== Testing VFS Support ==="

echo "1. Testing minimal VFS:"
python3 shell_emulator.py --vfs-path minimal.zip --startup-script test_vfs.sh

echo -e "\n2. Testing multi-file VFS:"
python3 shell_emulator.py --vfs-path multi_files.zip --startup-script test_vfs.sh

echo -e "\n3. Testing deep structure VFS:"
python3 shell_emulator.py --vfs-path deep_structure.zip --startup-script test_vfs.sh

echo -e "\n4. Testing non-existent VFS (error handling):"
python3 shell_emulator.py --vfs-path nonexistent.zip --startup-script test_vfs.sh 2>&1 | head -1
