users = [
    {
        "id": 1,
        "name": "Marina Lopes",
        "email": "marina.lopes@example.com",
    },
    {
        "id": 2,
        "name": "Bruno Reis",
        "email": "bruno.reis@example.com",
    },
]


def generate_next_id():
    existing_ids = [user["id"] for user in users]
    return max(existing_ids, default=0) + 1
