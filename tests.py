from functions.get_files_info import get_files_info 
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python import run_python_file


class GetFilesInfoTest():
    def test_valid_paths(self):
        result = get_files_info("calculator", ".")
        print("Result for current directory:")
        print(result)

        result = get_files_info("calculator", "pkg")
        print("Result for 'pkg' directory:")
        print(result)
    
    def test_invalid_paths(self):
        result = get_files_info("calculator", "/bin")
        print("Result for '/bin' directory:")
        print(result)

        result = get_files_info("calculator", "../")
        print("Result for '../' directory:")
        print(result)


class GetFileContentTest():
    def test_valid_paths(self):
        result = get_file_content("calculator", "main.py")
        print(result)
        result = get_file_content("calculator", "pkg/calculator.py")
        print(result)

    def test_invalid_paths(self):
        result = get_file_content("calculator", "/bin/cat")
        print(result)
        result = get_file_content("calculator", "pkg/does_not_exist.py")
        print(result)
    

class WriteFileTest():
    def test_valid_paths(self):
        result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
        print(result)
        result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
        print(result)

    def test_invalid_paths(self):
        result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
        print(result)


class RunPythonFile():
    def test_valid_inputs(self):
        result = run_python_file("calculator", "main.py")
        print(result)
        result = run_python_file("calculator", "main.py", ["3 + 5"])
        print(result)
    
    def test_invalid_inputs(self):
        result = run_python_file("calculator", "../main.py")
        print(result)
        result = run_python_file("calculator", "nonexistent.py")
        print(result)


if __name__ == "__main__":
    tester = RunPythonFile()
    tester.test_valid_inputs()
    tester.test_invalid_inputs()