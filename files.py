#  Working with different file types 
def write_numbers_to_file(): 
    numbers = [1, 2, 3, 4, 5] 
    with open("numbers.txt", "w") as file: 
        for number in numbers: 
            file.write(f"{number}\n") 
            
    # Open the file again in read mode to read its contents
    with open("numbers.txt", "r") as file:
        content = file.read()
        print(content)

if __name__ == "__main__":
    write_numbers_to_file()