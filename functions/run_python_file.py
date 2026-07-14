schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs the specified Python file and returns any output",
        "parameters": {
            "type": "object",
            "required": ["file_path"],
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to be run, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string"
                    },
                    "description": "Optional arguments to be passed when running the script"
                },
            },
        },
    },
}

import os
import subprocess

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
            
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        
        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_file]
        
        if args != None:
            command.extend(args)

        process = subprocess.run(command,capture_output=True, text=True,timeout=30)

        output = ""
        
        if process.returncode != 0:
            output += f"Process exited with code {process.returncode}\n"
        
        if process.stdout == "" and process.stderr == None:
            output += "No output produced\n"
        else:
            output += f"STDOUT: {process.stdout}\n"
            output += f"STDERR: {process.stderr}\n"

        return output

    except Exception as e:
        return f"Error: executing python file: {e}"
