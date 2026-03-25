import requests

BASE_URL = "https://re-cluster1.ps-redislabs.org:9443/v1"
AUTH = ("admin@rl.org", "lazNi3B")

# payload = {
#     "name": "test-db",
#     "memory_size": 1073741824,
#     "type": "redis",
#     "sharding": False
# }
# res = requests.post(f"{BASE_URL}/bdbs", json=payload, auth=AUTH, verify=False)
# print(res.json())

# roles = [
#     {"name": "db_viewer", "management": "db_viewer"},
#     {"name": "db_member", "management": "db_member"}
# ]

# for r in roles:
#     res = requests.post(f"{BASE_URL}/roles", json=r, auth=AUTH, verify=False)
#     print(res.json())
# res = requests.get(f"{BASE_URL}/roles", auth=AUTH, verify=False)
# print(res.json())

# users = [
#     {"email": "john.doe@example.com", "password": "123", "name": "John Doe", "role_uids": "db_viewer"},
#     {"email": "mike.smith@example.com", "password": "123", "name": "Mike Smith", "role_uids": "db_member"},
#     {"email": "cary.johnson@example.com", "name": "Cary Johnson", "role": "Admin"}
# ]

# for u in users:
#     res=requests.post(f"{BASE_URL}/users", json=u, auth=AUTH, verify=False)
#     print(res.json())

# res = requests.get(f"{BASE_URL}/users", auth=AUTH, verify=False)

# for u in res.json():
#     print(f"{u['name']} - {u['role']} - {u['email']}")

db_id = "3"

requests.delete(f"{BASE_URL}/bdbs/{db_id}", auth=AUTH, verify=False)