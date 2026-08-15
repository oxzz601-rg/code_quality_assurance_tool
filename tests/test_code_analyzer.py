import unittest
from services.code_analyzer import CodeAnalyzer

class TestCodeAnalyzer(unittest.TestCase):
    def test_check_indentation(self):
        analyzer = CodeAnalyzer()
        code = 'def test():\n  print(\'Hello World\')\n'
        analyzer.check_indentation(code, 'test.py')

    def test_check_line_length(self):
        analyzer = CodeAnalyzer()
        code = 'def test():\n  print(\'Hello World this is a very long line that should be split\')\n'
        analyzer.check_line_length(code, 'test.py')

    def test_check_function_length(self):
        analyzer = CodeAnalyzer()
        code = 'def test():\n  print(\'Hello World\')\n  print(\'Hello World\')\n  print(\'Hello World\')\n  print(\'Hello World\')\n  print(\'Hello World\')\n  print(\'Hello World\')\n  print(\'Hello World\')\n  print(\'Hello World\')\n  print(\'Hello World\')\n  print(\'Hello World\')\n  print(\'Hello World\')\n'
        analyzer.check_function_length(code, 'test.py')

if __name__ == '__main__':
    unittest.main()