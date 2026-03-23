import os
import json
from cryptography.fernet import Fernet
from getpass import getpass

# ----- SETUP -----
KEY_FILE = 'key.key'
DATA_FILE = 'vault.json'

# Generate encryption key (once)
def generate_key():
    key = Fernet.generate_key()
    with open(KEY_FILE, 'wb') as file:
        file.write(key)

# Load key
def load_key():
    return open(KEY_FILE, 'rb').read()

# Load vault
def load_data():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, 'r') as file:
        return json.load(file)

# Save vault
def save_data(data):
    with open(DATA_FILE, 'w') as file:
        json.dump(data, file, indent=4)

# ----- CORE FUNCTIONS -----
def add_password(fernet):
    website = input("Enter website: ")
    username = input("Enter username: ")
    password = getpass("Enter password (hidden): ")

    encrypted_pw = fernet.encrypt(password.encode()).decode()
    data = load_data()
    data[website] = {'username': username, 'password': encrypted_pw}
    save_data(data)
    print(f"[✔] Password for {website} saved securely.")

def view_password(fernet):
    website = input("Enter website to search: ")
    data = load_data()

    if website in data:
        username = data[website]['username']
        encrypted_pw = data[website]['password']
        decrypted_pw = fernet.decrypt(encrypted_pw.encode()).decode()
        print(f"\nWebsite: {website}")
        print(f"Username: {username}")
        print(f"Password: {decrypted_pw}\n")
    else:
        print("[!] No entry found for that website.")

def list_websites():
    data = load_data()
    if not data:
        print("[!] Vault is empty.")
        return
    print("\nSaved Websites:")
    for site in data:
        print(f" - {site}")
    print()

# ----- MAIN APP -----
def main():
    if not os.path.exists(KEY_FILE):
        print("[+] Generating encryption key...")
        generate_key()

    key = load_key()
    fernet = Fernet(key)

    print("🔐 Welcome to SecureVault – CLI Password Manager 🔐\n")

    while True:
        print("Choose an option:")
        print("1. Add a new password")
        print("2. View password")
        print("3. List saved websites")
        print("4. Exit")

        choice = input(">> ")

        if choice == '1':
            add_password(fernet)
        elif choice == '2':
            view_password(fernet)
        elif choice == '3':
            list_websites()
        elif choice == '4':
            print("Exiting... Stay safe! 🔒")
            break
        else:
            print("Invalid option. Try again.\n")

if __name__ == "__main__":
    main()