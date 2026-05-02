import csv 
 
# Writing CSV files 
def write_csv_file(): 
    students = [ 
        ["Name", "Age", "Grade"], 
        ["Alice", 20, "A"], 
        ["Bob", 19, "A"], 
        ["Charlie", 21, "A-"] 
    ] 
     
    with open("students.csv", "w", newline="") as file: 
        writer = csv.writer(file) 
        writer.writerows(students) 
 
# Reading CSV files 
def read_csv_file(): 
    with open("students.csv", "r") as file: 
        reader = csv.reader(file) 
        for row in reader: 
            print(row)

if __name__ == "__main__":
    write_csv_file()
    read_csv_file()