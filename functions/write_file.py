import os

from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes a string of content that is given as a parameter to a file that we open using the file_path that is given as a parameter. The file_path that we get as a parameter is relative to the current working directory. The content parameter is a string of text. On success, the function will return a message to inform us of the amount of characters(which is the len of the content parameter) that were written to the file that we opened using the file_path provided as a parameter",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path", "content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path for the file that we are supposed to open to write to. The file path is relative to the current working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The string that we are supposed to write to the file that we open using the file_path. This string will replace any other content that might exist already in the file that we opened or be the only content in the file if it's a new file that we create",
            ),
        },
    ),
)


def write_file(working_directory, file_path, content):
    try:
        working_directory_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_directory_abs, file_path))
        target_file_valid = (
            os.path.commonpath([working_directory_abs, target_file])
            == working_directory_abs
        )
        if not target_file_valid:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        os.makedirs(os.path.dirname(target_file), exist_ok=True)
        with open(target_file, "w") as file:
            file.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as error:
        return f"Error: {str(error)}"
