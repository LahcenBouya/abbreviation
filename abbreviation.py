full_name = input("Enter the first and the last name of your friends separated by comma: ").split(", ")

abbreviated_names = []

for name in full_name:
    name_parts = name.split()
    first_name = name_parts[0]
    last_name = name_parts[1]
    first_initial = first_name[0]
    last_initial = last_name[0]
    abbreviation = first_initial + "." + last_initial + "."
    abbreviated_names.append(abbreviation)

print("\n".join(abbreviated_names))
    
    

