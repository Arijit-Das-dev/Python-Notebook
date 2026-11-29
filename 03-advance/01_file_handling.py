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
        'w'     <- write a file content
        'x'     <- creates a file and writes into that file
        'a'     <- append some content into that file
        'b'     <- binary mode
        '+'     <- open a disk file for updating [reading and writing]
"""

# Mode = read / "r"
# "r" mode is used for reading a data.
# file which is going to be read have to exit first or it will throw an error.

f = open(file="text_file.txt", mode="r")
data = f.read()     # readig the data
print(data)         # printing the data
f.close()           # closing the file


