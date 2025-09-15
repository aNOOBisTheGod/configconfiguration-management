#!/usr/bin/env python3

import os
import sys
import re
import argparse
import zipfile
import hashlib
import base64

class ShellEmulator:
    def __init__(self, vfs_path=None, startup_script=None):
        self.vfs_name = "EmptyVFS"
        self.vfs_path = vfs_path
        self.startup_script = startup_script
        self.running = True
        self.vfs_data = {}
        self.vfs_hash = None
        self.config = {
            'vfs_path': vfs_path,
            'startup_script': startup_script
        }
        
        if vfs_path:
            self.load_vfs(vfs_path)
    
    def load_vfs(self, vfs_path):
        try:
            with zipfile.ZipFile(vfs_path, 'r') as zip_file:
                self.vfs_name = os.path.basename(vfs_path).replace('.zip', '')
                
                with open(vfs_path, 'rb') as f:
                    vfs_content = f.read()
                    self.vfs_hash = hashlib.sha256(vfs_content).hexdigest()
                
                for file_info in zip_file.infolist():
                    if not file_info.is_dir():
                        with zip_file.open(file_info) as f:
                            content = f.read()
                            try:
                                self.vfs_data[file_info.filename] = content.decode('utf-8')
                            except UnicodeDecodeError:
                                self.vfs_data[file_info.filename] = base64.b64encode(content).decode('ascii')
                                
        except FileNotFoundError:
            print(f"Error: VFS file not found: {vfs_path}")
            sys.exit(1)
        except zipfile.BadZipFile:
            print(f"Error: Invalid VFS format: {vfs_path}")
            sys.exit(1)
        except Exception as e:
            print(f"Error loading VFS: {e}")
            sys.exit(1)
    
    def expand_variables(self, text):
        def replace_var(match):
            var_name = match.group(1)
            return os.environ.get(var_name, f'${var_name}')
        
        return re.sub(r'\$(\w+)', replace_var, text)
    
    def parse_command(self, line):
        line = line.strip()
        if not line:
            return None, []
        
        line = self.expand_variables(line)
        parts = line.split()
        return parts[0], parts[1:]
    
    def execute_command(self, command, args):
        if command == "exit":
            self.running = False
            return
        
        if command == "conf-dump":
            for key, value in self.config.items():
                print(f"{key}: {value}")
            return
        
        if command == "vfs-info":
            print(f"VFS Name: {self.vfs_name}")
            if self.vfs_hash:
                print(f"VFS Hash (SHA-256): {self.vfs_hash}")
            else:
                print("VFS Hash: Not available (no VFS loaded)")
            return
        
        if command in ["ls", "cd"]:
            print(f"{command} {' '.join(args)}")
            return
        
        print(f"Unknown command: {command}")
    
    def execute_startup_script(self):
        if not self.startup_script:
            return
            
        try:
            with open(self.startup_script, 'r') as f:
                for line_num, line in enumerate(f, 1):
                    line = line.strip()
                    if not line or line.startswith('#'):
                        continue
                    
                    print(f"{self.vfs_name}$ {line}")
                    command, args = self.parse_command(line)
                    
                    if command:
                        self.execute_command(command, args)
                        if not self.running:
                            break
                    
        except FileNotFoundError:
            print(f"Error: Startup script not found: {self.startup_script}")
            sys.exit(1)
        except Exception as e:
            print(f"Error executing startup script at line {line_num}: {e}")
            sys.exit(1)
    
    def run(self):
        print(f"Shell Emulator started with VFS: {self.vfs_name}")
        
        self.execute_startup_script()
        
        while self.running:
            try:
                line = input(f"{self.vfs_name}$ ")
                command, args = self.parse_command(line)
                
                if command:
                    self.execute_command(command, args)
                    
            except KeyboardInterrupt:
                print("\nUse 'exit' to quit")
            except EOFError:
                break

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Shell Emulator')
    parser.add_argument('--vfs-path', help='Path to VFS archive')
    parser.add_argument('--startup-script', help='Path to startup script')
    
    args = parser.parse_args()
    
    emulator = ShellEmulator(vfs_path=args.vfs_path, startup_script=args.startup_script)
    emulator.run()
