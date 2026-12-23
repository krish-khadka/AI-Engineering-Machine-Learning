import json
file_path = "students.json"
def update_records(file_path):
    try:
        with open(file_path, "r") as file:
            data = json.load(file)
            file.close()

        for item in data:
            if item["score"] >= 50:
                item["status"] = "Pass"
            else:
                item["status"] = "Fail"

        out_file= open("updated_data.json", "w")
        json.dump(data, file, indent=4)
        out_file.close()

        print("Records updated successfully!")

    except FileNotFoundError:
        print("File not found!")
        print("File not found")

update_records("students.json")
