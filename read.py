# Reading from a file 
def read_entire_file(): 
    with open("example.txt", "r") as file:  # "r" = read mode 
        content = file.read()  # Read entire file 
        print(content)

if __name__ == "__main__":
    read_entire_file() 