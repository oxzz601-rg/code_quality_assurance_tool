import os
import re
from pathlib import Path

def get_files(path):
    files = []
    for root, dirs, filenames in os.walk(path):
        for filename in filenames:
            if filename.endswith('.py'):
                files.append(os.path.join(root, filename))
    return files

def read_file(path):
    with open(path, 'r') as file:
        return file.read()