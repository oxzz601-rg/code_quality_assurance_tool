import re
from utils.helper import get_files, read_file

class CodeAnalyzer:
    def __init__(self):
        self.rules = [
            self.check_indentation,
            self.check_line_length,
            self.check_function_length
        ]

    def analyze_codebase(self, path):
        files = get_files(path)
        for file in files:
            code = read_file(file)
            for rule in self.rules:
                rule(code, file)

    def check_indentation(self, code, file):
        lines = code.split('\n')
        for i, line in enumerate(lines):
            if re.match('^\s*', line).group(0) != '' and len(re.match('^\s*', line).group(0)) % 4 != 0:
                print(f'{file}:{i+1}: Indentation is not a multiple of 4')

    def check_line_length(self, code, file):
        lines = code.split('\n')
        for i, line in enumerate(lines):
            if len(line) > 80:
                print(f'{file}:{i+1}: Line is longer than 80 characters')

    def check_function_length(self, code, file):
        functions = re.findall('def .*?:', code)
        for func in functions:
            func_name = func.split('def ')[1].split('(')[0]
            func_code = re.search(func + '.*?\n', code, re.DOTALL).group(0)
            lines = func_code.split('\n')
            if len(lines) > 10:
                print(f'{file}: Function {func_name} is longer than 10 lines')

analyzer = CodeAnalyzer()

def analyze_codebase(path):
    analyzer.analyze_codebase(path)