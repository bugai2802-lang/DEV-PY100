# TODO Найдите количество книг, которое можно разместить на дискете
one_book_in_kb = (25 * 50 * 100*4) / 1024
disk_in_kb = 1.44 * 1024
count_of_books_in_disk=int(disk_in_kb / one_book_in_kb)
print("Количество книг, помещающихся на дискету:", count_of_books_in_disk )
