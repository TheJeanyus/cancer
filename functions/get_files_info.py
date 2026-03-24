import os

def get_files_info(working_directory, directory="."):
    try:
        #Initialize logging message
        dir_info = f"Result for '{directory}' directory:\n"

        #Get info regarding the provided paths
        working_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_path, directory))

        #Validate the provided path is withing the expected scope and exists
        if os.path.commonpath([working_path, target_dir]) != working_path:
            return dir_info + f'\tError: Cannot list {directory} as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return dir_info + f'\tError: "{directory}" is not a directory'
        
        #Iterate over the provided directory and collect info
        for path in os.scandir(target_dir):
            dir_info += f"\t- {path.name}: file_size={path.stat().st_size} bytes, is_dir={path.is_dir()}\n"
        return dir_info


    except Exception as e:
        return f"Error: Exception with message {e}"
    except OSError as os_e:
        return f"Error: OS Error occured {os_e}"
