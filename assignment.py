# file_rw.py

try:
    # Ask user for the input file
    input_file = input("Enter the filename to read: ")

    with open(input_file, "r") as f:
        content = f.read()

    # Modify the content (example: convert to uppercase)
    modified_content = content.upper()

    # Write modified content to a new file
    with open("modified_" + input_file, "w") as f:
        f.write(modified_content)

    print(f"✅ Modified file created: modified_{input_file}")

except FileNotFoundError:
    print("❌ Error: The file was not found.")
except PermissionError:
    print("❌ Error: You don’t have permission to read/write this file.")
except Exception as e:
    print(f"⚠️ An unexpected error occurred: {e}")
