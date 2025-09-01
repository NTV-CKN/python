dict = {
    "Full Name": "Nguyen Truong A",
    "Class": 12,
    12: 12
}

print(dict, dict[12], dict["Full Name"], sep="\n")

dict.update({
    "Ahihi": 123, "Full Name": "Nguyen Truong B"
})

for (key, value) in dict.items():
    print(key, " - ", value)

dict["123"] = 123

print(dict)

print(dict.pop("Full Name"))
print(dict)
