from cryptography.fernet import Fernet

#begin
'''
def write_key():
    key = Fernet.generate_key()
    with open('key.key', 'wb') as key_file:
        key_file.write(key) '''
#end

def load_key():
    file = open("key.key", "rb")
    key = file.read()
    file.close()
    return key

print()
master_pwd = input("What is the Master Password? ")

key = load_key() + master_pwd.encode()
fer = Fernet(key)

def view():
    print()
    with open('passwords.txt', 'r') as f:
        for line in f.readlines():
            data = line.rstrip()
            user, pwd = data.split("|")
            print("Account:", user, "| Password:", str(fer.decrypt(pwd.encode()), 'utf-8'))

def add():
    name = input("Account Name: ")
    pwd = input("Password: ")

    with open('passwords.txt', 'a') as f:
        f.write(name + "|" + fer.encrypt(pwd.encode()).decode() + "\n")

while True:
    mode = input("\nWould you like to add a new password or view existing ones (view/add/quit)? \n").lower().strip()
    if mode == "quit":
        break
    if mode == "view":
        view()   
    elif mode == "add":
        add()
    else:
        print("Invalid mode.")
        continue

