import json

collect_data = 'collect_dataa.json'
file2 = {
        "name":"shahroz",
        "fathername":"zafar",
        "address":"471 ram.",
        "current working":"IT",
        "working":"IT"
        }

with open(collect_data,'w') as file:
    json.dump(file2,file, indent=3)
    print("File written")
