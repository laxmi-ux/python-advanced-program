'''
file=input("Enter the file name eixst or not: \n")
try:
    with open('guvi.png','rb') as binary_file:
    data=binary_file.read()
    print(image_data)

except Exception as identifier:
    print(identifier)
    print('file not eixst')

    '''

with open("guvi.txt","r") as file:
    data=file.readline()
    data=file.tell()  #the tell() method returns the current file position in a file stream.

    print(data)
    data=file.seek(53)    # (current file position )   # in python , seek() function is used 
                             # to change the position of the file handle to a give specifice position . 
                             # File handle  is like a cursor , which defines from where the data g=has 
                             # to be read or written in the file.
