# Script which will take a folder name and generate a folder with that name, create three subfolders (Python, TypeScript, Java), and create a readme.md file in the main folder.
# Should work with python3

# It should create everything in current directory
import os
import sys

def main():
    if len(sys.argv) != 2:
        print("Usage: python generate.py <folder_name>")
        return

    folder_name = sys.argv[1]
    
    # Create the main folder
    os.makedirs(folder_name, exist_ok=True)

    # Create subfolders for each language
    languages = ["Python", "Java", "TypeScript"]
    for lang in languages:
        lang_folder = os.path.join(folder_name, lang)
        os.makedirs(lang_folder, exist_ok=True)

    # Create a readme.md file
    readme_path = os.path.join(folder_name, "readme.md")
    with open(readme_path, 'w') as readme_file:
        readme_file.write(f"# {folder_name}\n\nThis folder contains implementations of the {folder_name} problem in Python, Java, and TypeScript.")

if __name__ == "__main__":
    main()