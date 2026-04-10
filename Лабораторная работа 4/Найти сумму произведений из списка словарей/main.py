import json

# TODO решите задачу
OUTPUT_FILE="input.json"
def task() -> float:
    with open(OUTPUT_FILE, encoding='utf-8') as file:
        j_f=json.load(file)
        count=0
        for line in j_f:
            count+=line["score"]*line["weight"]
    return count



print(round(task(),3))
