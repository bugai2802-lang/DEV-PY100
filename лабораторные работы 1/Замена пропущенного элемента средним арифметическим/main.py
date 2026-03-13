numbers = [2, -93, -2, 8, None, -44, -1, -85, -14, 90, -22, -90, -100, -8, 38, -92, -45, 67, 53, 25]


numbers2 = numbers.copy()
del numbers2[4]
sum_of_nambers=sum(numbers2)   # TODO заменить значение пропущенного элемента средним арифметическим
length_of_numbers=len(numbers)
average=sum_of_nambers/length_of_numbers
numbers[4]=round(average,2)
print("Измененный список:", numbers)
