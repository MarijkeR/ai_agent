schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "required": ["directory"],
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    if directory == ".":
        file_list = "Result for current directory:"
    else:
        file_list = f"Result for '{directory}' directory:"
    
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        
        if not os.path.isdir(target_dir):
            file_list += f'\n    Error: "{directory}" is not a directory'
            return file_list
        
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        
        if not valid_target_dir:
            file_list += f'\n    Error: Cannot list "{directory}" as it is outside the permitted working directory'
            return file_list
        
        dir_contents = os.listdir(target_dir)
    
        for item in dir_contents:
            if item[0] == "." or item[0] == "_":
                continue
            file_size = os.path.getsize(f"{target_dir}/{item}")
            is_dir = os.path.isdir(f"{target_dir}/{item}")

            file_list += f"\n    - {item}: file_size={file_size}, is_dir={is_dir}"
    except Exception as e:
        file_list += f"\n    Error: {e}"
    
    return file_list