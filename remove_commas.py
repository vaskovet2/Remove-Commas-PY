import os

def remove_commas_from_files(folder="."):
    # Loop through all files in the given folder
    for filename in os.listdir(folder):
        if filename.endswith(".txt"):  # Only process .txt files
            filepath = os.path.join(folder, filename)
            
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()
            
            # Remove all commas
            new_content = content.replace(",", "")
            
            # Overwrite the file
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(new_content)
            
            print(f"Processed: {filename}")

if __name__ == "__main__":
    remove_commas_from_files(".")  # "." means current folder
