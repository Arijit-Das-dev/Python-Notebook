# ==========================================
# FILE HANDLING / FILE IO
# ==========================================

"""
Python can be used to perform operation on a file. (read & write)

Types of files :
    
    Text file       - [.txt, .docx, .log]
    Binary files    - [.mp4, .jpeg, .mov, .png]
"""

# Mode = read / "r"
# "r" mode is used for reading a data.
# file which is going to be read have to exit first or it will throw an error.

f = open(file="text_file.txt", mode="r")
data = f.read()     # readig the data
print(data)         # printing the data
f.close()           # closing the file

