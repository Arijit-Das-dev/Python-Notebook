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

**Notes :
        a, w, x modes first creates the file if not exists
        r mode ensures if the file exists or it will throw error if the file not exists.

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
"""
ensures if file exists or not
            |
prints all the file content
            |
closed the file
"""

file1 = open(file="file_name.txt", mode="r")
data1 = file1.read()        # readig the data
print(data1)                # printing the data
file1.close()               # closing the file


# Mode = write / "w"
# "w" mode is used for writting into a file by truncating the previous content.
# first ensures that the file exists, if no file exists, it will create the file then write into that file by truncating the previous content.
"""
check if file exists or not
            |
removes the previous file content
            |
write new content into that file
"""

file2 = open(file="file_name.txt", mode="w")
data2 = file2.write("Focus on hitting each key cleanly without looking down at your keyboard.")
file2.close()


# Mode = append / "a"
# "a" mode is used for appending content into a file by creating the file first
"""
creates the file
        |
append content into that file
        |
close the file
"""

file3 = open(file="file_name.txt", mode="a")
data3 = file3.write("""The quick brown fox jumps over the lazy dog near the quiet river.
        Typing accurately requires steady rhythm, proper posture, and consistent daily practice.
        Focus on hitting each key cleanly without looking down at your keyboard.
        Speed will naturally improve once your fingers build reliable muscle memory.
        Keep your wrists relaxed and take short breaks to prevent hand fatigue."""
        )
file3.close()


# Mode = create and append / "x"
# "x" mode is used for creating a file if does not exists and write into that file, if file exists already it will throw an error
"""
ensures file does not exit
            |
creates the file 
            |
write the content into that file
"""

file4 = open(file="file_name.txt", mode="x")
data4 = file4.write("Hello")
print(data4)
file4.close()



# with keyword syntax
with open(file="file_name.txt", mode="r") as f:
    data = f.read()
    print(data)
    f.close()