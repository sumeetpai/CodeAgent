#functions/get_files_info.py
import os
from google.genai import types
def get_files_info(working_directory, directory='.'):
    abs_working_dir = os.path.abspath(working_directory)
    abs_directory = os.path.abspath(os.path.join(working_directory,directory))

    if not abs_directory.startswith(abs_working_dir):
        return f"Error: '{directory}' is not in the working dir " #guard-rail to ensure LLM accesses correct directory and not running outside/ overwriting sensitive files

    final_response=""
    contents = os.listdir(abs_directory)

    for content in contents:
        content_path = os.path.join(abs_directory,content)
        is_dir = os.path.isdir(content_path) #checking if its a directory or file
        size = os.path.getsize(content_path) #size of file
        final_response += f'{content} : file_size = {size}, is_dir= {is_dir}\n'
    
    return final_response

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)