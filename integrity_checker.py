import hashlib
import os

def calculate_hash(file_path):
    sha256 = hashlib.sha256()
    try:
        with open(file_path, "rb") as file:
            while chunk := file.read(4096):
                sha256.update(chunk)
        return sha256.hexdigest()
    except FileNotFoundError:
        return None

file_path = input("Enter file path to check integrity: ")

original_hash = calculate_hash(file_path)

if original_hash:
    print("\nOriginal Hash Value:")
    print(original_hash)

    input("\nPress Enter after modifying the file (or not modifying)...")

    new_hash = calculate_hash(file_path)

    print("\nNew Hash Value:")
    print(new_hash)

    if original_hash == new_hash:
        print("\n✅ File is NOT modified.")
    else:
        print("\n⚠️ File HAS BEEN modified!")
else:
    print("❌ File not found. Please check the path.")
