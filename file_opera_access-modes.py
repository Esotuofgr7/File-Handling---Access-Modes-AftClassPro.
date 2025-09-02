# Open the File in Read mode 
file_read = open('coding.txt', 'r', encoding='utf-8')
print("File in Read Mode -")
print(file_read.read())
file_read.close()

# Open the File in Write Mode 
file_write = open('sandy.txt', 'w')
# Write in the File
file_write.write("File in Write Mode....")
file_write.write("Hi! I am Penguin. I am 1 year old")
file_write.close()

# Open the File in Append Mode
file_apppend = open('sandy.txt', 'a')
# Append in the File
file_apppend.write("\n File in Append Mode")
file_apppend.write("Hi! I am Penguin. I am 1 year old")
file_apppend.close()

# Open the File in Read and Write Mode ('r+')
# Make sure the file exists before using 'r+'
file_read_write = open('sandy.txt', 'r+')
print("\nFile in Read and Write Mode - Before Writing:")
print(file_read_write.read())
file_read_write.seek(0)  # Move cursor to the beginning
file_read_write.write("Updated content in Read and Write Mode.")
file_read_write.close()

# Open the File in Write and Read Mode ('w+')
file_write_read = open('playful.txt', 'w+')
file_write_read.write("Playful means full of fun, energy, and light-heartedness.")
file_write_read.seek(0)
print("\nFile in Write and Read Mode:")
print(file_write_read.read())
file_write_read.close()

# Open the File in Append and Read Mode ('a+')
file_append_read = open('destroyed.txt', 'a+')
file_append_read.write("\nDestroyed means completely ruined or rendered unusable.")
file_append_read.seek(0)
print("\nFile in Append and Read Mode:")
print(file_append_read.read())
file_append_read.close()
