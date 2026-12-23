# def check_user_access(user_role, user_config) -> None:
#     if user_role == "admin":
#         print("Access granted")

#     if user_config is None:
#         print("Warning: Missing configuration!")

# def compare_data(list_a,list_b):
#     if list_a == list_b:
#         return "List are identical in content"
#     return "Lists differ"


def check_user_access(user_role, user_config):
    if user_role == "admin":
        print("Access granted")

    if user_config is None:
        print("Warning: Missing configuration!")


def compare_data(list_a, list_b):
    if list_a == list_b:
        return "Lists are identical in content"

    return "Lists differ"

check_user_access("admin",None)