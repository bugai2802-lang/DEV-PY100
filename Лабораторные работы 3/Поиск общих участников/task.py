# TODO Напишите функцию find_common_participants


def find_common_participants(one_str,second_str,sep=','):
    one_str=set(one_str.split(sep))
    second_str=set(second_str.split(sep))
    result=list(one_str.intersection(second_str))
    result.sort()
    return result



participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"
c=find_common_participants(participants_first_group,participants_second_group,sep='|')
print(c)
# TODO Проверьте работу функции с разделителем отличным от запятой
