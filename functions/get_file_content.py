import os
from config import READ_LIMIT

def get_file_content(working_directory, file_path):
    try:
        #Initialize logging message
        content = f"Reading {file_path}...\n"

        #Get info regarding the provided paths
        working_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_path, file_path))

        #Validate the provided path is withing the expected scope and exists
        if os.path.commonpath([working_path, target_file]) != working_path:
            return content + f'\tError: Cannot read {file_path} as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return content + f'\tError: File not found or is not a regular file: "{file_path}"'
        
        #Read from target file
        with open(target_file) as f:
            content += f.read(READ_LIMIT)
            # After reading the first MAX_CHARS...
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {READ_LIMIT} characters]'
        
        content += "\n-----------------------------------------\n"
        return content
        
        
    
    except Exception as e:
        return f"Error: Exception with message {e}"
    except OSError as os_e:
        return f"Error: OS Error occured {os_e}"