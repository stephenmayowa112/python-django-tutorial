import json 
 
# Writing JSON files 
def write_json_file(): 
    data = { 
        "students": [ 
            {"name": "Alice", "age": 20, "courses": ["Math", "Physics"]}, 
            {"name": "Bob", "age": 19, "courses": ["Chemistry", "Biology"]}, 
            {"name": "Charlie", "age": 21, "courses": ["Math", "Computer Science"]} 
        ], 
        "school": "Python University", 
        "year": 2024 
    } 
     
    with open("school_data.json", "w") as file: 
        json.dump(data, file, indent=4)  # indent=4 makes it readable 
 
# Reading JSON files 
def read_json_file(): 
    with open("school_data.json", "r") as file: 
        data = json.load(file) 
         
        print(f"School: {data['school']}") 
        print(f"Year: {data['year']}") 
        print("Students:") 
        for student in data["students"]: 
            print(f"  {student['name']} ({student['age']}) - {', '.join(student['courses'])}")

if __name__ == "__main__":
    write_json_file()
    read_json_file()
