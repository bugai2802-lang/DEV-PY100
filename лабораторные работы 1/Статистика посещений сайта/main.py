users = ['user1', 'user2', 'user3', 'user1', 'user4', 'user2']

a={"Общее количество":0, "Уникальные посещения":0}
a["Общее количество"]=len(users)
a["Уникальные посещения"]=len(set(users))
print(a)