def add(patients, name, age, disease):
    patients.append({"Name": name, "Age": age, "Disease": disease})
    print(f" Patient {name} added successfully.")
    return patients


def search(patients, disease):
    result = [p["Name"] for p in patients if p["Disease"].lower() == disease.lower()]
    if result:
        return result
    else:
        return ["No patients found with this disease"]
patients = []
n = int(input("Enter number of patients to register: "))
for i in range(n):
    print(f"\nEnter details of patient {i+1}:")
    name = input("Name: ")
    age = int(input("Age: "))
    disease = input("Disease: ")
    patients = add(patients, name, age, disease)

search_disease = input("\nEnter disease to search patients: ")
found = search(patients, search_disease)
print(f"\nPatients with {search_disease}: {found}")