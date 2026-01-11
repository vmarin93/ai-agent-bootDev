import os
import subprocess

from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Uses subprocess python library to run the python comand alongside the python file and any other possible arguments that we pass in when calling the function. It makes up the python file from the file_path parameter passed in to the function. The file_path paramter is relative to the current working directory. The args parameter is optional and is set to None by default. If is not None the function will add all parameters in the args list to the command that we are building to use when we call subprocess.run.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path that leads us to the python file that the function needs to be able to form the command for subprocess.run function which we are going to call within this function. The file path is relative to the current working directory and it has to be a python file, by which I mean it has to end in the file extension .py. It is a rquired argument",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="An array of strings that will constitute possible arguments that we can use to form the command for subprocess.run function call that we are going to call from within this function. args is a optional argument and it is set to be None. The function will check to see if it's not None and only then will proceed to use the strings within the args array to build the command we are going to feed subprocess.run",
            ),
        },
    ),
)


def run_python_file(working_directory, file_path, args=None):
    try:
        working_directory_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_directory_abs, file_path))
        target_file_valid = (
            os.path.commonpath([working_directory_abs, target_file])
            == working_directory_abs
        )
        if not target_file_valid:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_file]
        if args:
            command.extend(args)
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=30,
            cwd=working_directory,
        )
        result_outcomes = []
        if result.returncode != 0:
            result_outcomes.append(f"Process exited with code {result.returncode}")
        if not result.stdout and not result.stderr:
            result_outcomes.append("No output produced")
        if result.stdout:
            result_outcomes.append(f"STDOUT:\n{result.stdout}")
        if result.stderr:
            result_outcomes.append(f"STDERR:\n{result.stderr}")
        return "\n".join(result_outcomes)
    except Exception as error:
        return f"Error: executing Python file: {str(error)}"
