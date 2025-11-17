import csv, random, string, os

def gen_pwd(valid=True):
    if valid:
        return "A" + "b"*6 + "1@"
    else:
        return "abc12345"  # 弱口令

os.makedirs("data", exist_ok=True)
with open("data/users_valid.csv","w",newline="") as f:
    w = csv.writer(f); w.writerow(["username","password"])
    for i in range(3):
        w.writerow([f"user{i}", gen_pwd(True)])

with open("data/users_invalid.csv","w",newline="") as f:
    w = csv.writer(f); w.writerow(["username","password","reason"])
    for i in range(3):
        w.writerow([f"bad{i}", gen_pwd(False), "weak_password"])

print("generated.")
