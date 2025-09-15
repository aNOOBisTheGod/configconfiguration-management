#!/usr/bin/env python3

import os
import sys
import re
import argparse

class ShellEmulator:
    def __init__(self, vfs_path=None, startup_script=None):
        self.vfs_name = "EmptyVFS"
        self.vfs_path = vfs_path
        self.startup_script = startup_script
        self.running = True
        self.config = {
            'vfs_path': vfs_path,
            'startup_script': startup_script
        }
    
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
