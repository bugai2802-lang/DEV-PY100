import csv
import json

# TODO импортировать необходимые модули


INPUT_FILENAME = "input.csv"
OUTPUT_FILENAME = "output.json"


def task() -> None:
    data=[]
    with open(INPUT_FILENAME, encoding='utf-8') as file:
        csv_reader=csv.DictReader(file)# TODO считать содержимое csv файла
        for i in csv_reader:
            data.append(i)
    with open(OUTPUT_FILENAME, 'w',encoding='utf-8') as json_file:
        json_file.write(json.dumps(data, indent=4))
     # TODO Сериализовать в файл с отступами равными 4


if __name__ == '__main__':
    # Нужно для проверки
    task()

    with open(OUTPUT_FILENAME, encoding="utf-8") as output_f:
        for line in output_f:
            print(line, end="")
