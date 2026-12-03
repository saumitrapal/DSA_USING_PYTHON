dictionary = {
    "value": 5,
    "next": {
        "value": 9,
        "next": {
            "value":8,
            "next": None
        }
    }
}

print(dictionary["next"]["next"]["next"])