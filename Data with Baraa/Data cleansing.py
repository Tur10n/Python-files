# "968-Maria, ( D@t@ Engineer ) ;; 27y  "

# name: Maria | role: Data Engineer | age: 27


var = "968-Maria, ( D@t@ Engineer ) ;; 27y  "
#cleaned_var = var.replace("968-", "")#.replace("( D@t@ Engineer )", "").replace(";;", "").replace("y", "").strip()
name = var.split("-")[1].split(",")[0].strip()
print(name)
role = var.split("(")[1].split(")")[0].replace("@", "a").strip()
print( role)
age = var.split(";;")[1].replace("y", "").strip()
print(age)
print(f"name: {name} | role: {role} | age: {age}")
