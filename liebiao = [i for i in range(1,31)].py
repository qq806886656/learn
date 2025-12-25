users = [
    {"username": "bob", "age": 25},
    {"username": "alice", "age": 30},
    {"username": "tom", "age": 20}
]
def organize_users(users):
    result = []

    for user in users:
        info = {}
        username = user["username"]
        age = user["age"]
        
        info["username"] = username
        info["age"] = age
        result.append(info)


    return result
final_result = organize_users(users)
print(final_result)
