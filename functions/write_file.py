import os

def write_file(working_directory, file_path, content):
    try:
        #Initialize logging message
        result = f"Writing to file: {file_path}\n"

        #Get info regarding the provided paths
        working_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_path, file_path))

        #Validate the provided path is withing the expected scope and exists
        if os.path.commonpath([working_path, target_file]) != working_path:
            return result + f'\tError: Cannot write to {file_path} as it is outside the permitted working directory'
        if os.path.isdir(target_file):
            return result + f'\tCannot write to "{file_path}" as it is a directory'
        
        #Create necessary dirs and write to the file
        os.makedirs(os.path.dirname(target_file), exist_ok=True)
        with open(target_file, mode="w") as f:
            f.write(content)
        
        return result + f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        

    except Exception as e:
        return f"Error: Exception with message {e}"
    except OSError as os_e:
        return f"Error: OS Error occured {os_e}"