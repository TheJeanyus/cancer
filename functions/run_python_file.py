import os
import subprocess

def run_python_file(working_directory, file_path, args=None):
    try:
        #Initialize logging message
        result = f"--------------------------\nExecuting file: {file_path}\n--------------------------\n"

        #Get info regarding the provided paths
        working_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_path, file_path))

        #Validate the provided path is withing the expected scope and exists
        if os.path.commonpath([working_path, target_file]) != working_path:
            return result + f'\tError: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return result + f'\t"{file_path}" does not exist or is not a regular file'
        if target_file[-3:] != ".py":
            return result + f'\t"{file_path}" is not a Python file'
        
        command = ["python", target_file]
        if args != None:
            command.extend(args)
        completed = subprocess.run(command, capture_output=True, text=True,timeout=30, cwd=working_directory)        
        if completed.returncode:
            result += f"Process exited with code {completed.returncode}\n"
        if completed.stdout == "" and completed.stderr == "":
            result += f"No output produced"
        else:
            result += f"STDOUT:{completed.stdout}\nSTDERR:{completed.stderr}\n"
        result += "--------------------------\n\n"
        return result
    
    except Exception as e:
        return f"Error: Executing Python file: {e}"
    except OSError as os_e:
        return f"Error: OS Error occured {os_e}"
