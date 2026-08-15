import argparse
import os
import re
from pathlib import Path
from utils import helper
from services import code_analyzer

def main():
    parser = argparse.ArgumentParser(description='Code Quality Assurance Tool')
    parser.add_argument('--path', help='Path to the codebase', required=True)
    args = parser.parse_args()
    code_analyzer.analyze_codebase(args.path)

if __name__ == '__main__':
    main()