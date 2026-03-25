from google.genai import types


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Lists contents of a specified file at the provided file path",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path of the file who's contents you wish to view."
            )
        },
        required=["file_path"]
    )
)

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write the provided contents to a file at the specified file path. If the file already exists, the contents will be overwritten with the new contents",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path of the file being written to. Either a new file location or an old file to overwrite."
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The contents to write to the provided file path. Contents will overwrite existing files."
            )
        },
        required=["file_path", "content"]
    )
)

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a target python file with the provided arguments, use cautiously.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path of the python file we want to execute."
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="A list of command line arguments to pass to the python file we are running.",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="An argument passed to the python file being executed as a command line argument"
                )
            )
        },
        required=["file_path"]
    )
)

available_functions = types.Tool(
    function_declarations=[schema_get_files_info, schema_get_file_content, schema_write_file, schema_run_python_file]
)