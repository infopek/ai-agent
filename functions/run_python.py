import os
import subprocess

from google.genai import types


def run_python_file(working_directory, file_path, args=[]):
    full_path = os.path.join(working_directory, file_path)
    if not os.path.abspath(full_path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(full_path):
        return f'Error: File "{file_path}" not found.'
    
    if not full_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    try:
        completed_process = subprocess.run(["python3", file_path] + args,
            capture_output=True, timeout=30, cwd=os.path.dirname(full_path))
        
        non_zero_result_str = ""
        if completed_process.returncode != 0:
            non_zero_result_str = f"Process exited with code {completed_process.returncode}"
        
        if non_zero_result_str == "" and completed_process.stdout == "" and completed_process.stderr == "":
            return "No output produced."

        result = f"""STDOUT:{completed_process.stdout}, STDERR:{completed_process.stderr}, 
                    {non_zero_result_str}"""
        return result
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file with optionals args provided.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to the Python file which will be run."
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING
                ),
                description="Optional arguments belonging which are to be supplied to the Python file."
            ),
        },
    ),
)
