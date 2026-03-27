# TODO Напишите функцию для поиска индекса товара
def poisk_po_indexu(list_of_product, need_tovar):
    for i in list_of_product:
        if need_tovar in list_of_product:
            return list_of_product.index(need_tovar)
        else:
            return None



items_list = ['яблоко', 'банан', 'апельсин', 'груша', 'киви', 'банан']

for find_item in ['банан', 'груша', 'персик']:
    index_item = poisk_po_indexu(items_list,find_item)  # TODO Вызовите функцию, что получить индекс товара
    if index_item is not None:
        print(f"Первое вхождение товара '{find_item}' имеет индекс {index_item}.")
    else:
        print(f"Товар '{find_item}' не найден в списке.")
