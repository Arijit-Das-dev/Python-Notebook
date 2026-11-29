# ==========================================
# FILE HANDLING / FILE IO
# ==========================================

"""
Python can be used to perform operation on a file. (read & write)

Types of files :
    
    Text file       - [.txt, .docx, .log]
    Binary files    - [.mp4, .jpeg, .mov, .png]

MODES :
        'r'     <- opening and reading a file content
        'w'     <- for writting some content into a file by truncating the previous content from that file.
        'x'     <- creates a file and writes into that file
        'a'     <- append some content into that file at the end
        'b'     <- for openning a binary file
        '+'     <- open a disk file for updating [reading and writing]

For opening :
        # we use this function
        (function) def open(
                    file: FileDescriptorOrPath,
                    mode: OpenTextMode = "r",
                    buffering: int = -1,
                    encoding: str | None = None,
                    errors: str | None = None,
                    newline: str | None = None,
                    closefd: bool = True,
                    opener: _Opener | None = None
                )
"""

# Mode = read / "r"
# "r" mode is used for reading a data.
# file which is going to be read have to exit first or it will throw an error.

f = open(file="examples/demo_text.txt", mode="r")
data = f.read()     # readig the data
print(data)         # printing the data
f.close()           # closing the file


# Mode = write / "w"
# "w" mode is used for writting into a file