#!/usr/bin/env python3

import os
import sys
import re

class ShellEmulator:
    def __init__(self):
        self.vfs_name = "EmptyVFS"
        self.running = True
    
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
        
        if command in ["ls", "cd"]:
            print(f"{command} {' '.join(args)}")
            return
        
        print(f"Unknown command: {command}")
    
    def run(self):
        print(f"Shell Emulator started with VFS: {self.vfs_name}")
        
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
    emulator = ShellEmulator()
    emulator.run()
