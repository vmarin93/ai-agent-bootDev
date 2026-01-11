import os

from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads a maximum of 10000 characters from the file that we mention as a paramter file_path as long as the file_path is withing the permitted working directory. If the file we are trying to read is larger than 10000 characters, the function will append a message at the end of it's output to inform us that the output was truncated after reading the first 10000 characters from the file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path where we can find the file that we are going to open to read from. The file path is relative to the working directory",
            )
        },
    ),
)


def get_file_content(working_directory, file_path):
    try:
        working_directory_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_directory_abs, file_path))
        valid_target_file = (
            os.path.commonpath([working_directory_abs, target_file])
            == working_directory_abs
        )
        if not valid_target_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        with open(target_file, "r") as file:
            content = file.read(10000)
            extra_content = file.read(1)
            if len(extra_content) >= 1:
                content += f'[...File "{file_path}" truncated at 10000 characters]'
            return content
    except Exception as error:
        return f"Error: {str(error)}"
