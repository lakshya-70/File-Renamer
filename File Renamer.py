#63th github project --> File Renamer
print('----------File Renamer----------')
import os


def main():
    print("FILE RENAMER")
    
    folder = input("Folder path (or press Enter for current folder): ").strip()
    if not folder:
        folder = "."
        
    if not os.path.isdir(folder):
        print("Error: That folder does not exist.")
        return

    base_name = input("New base name (e.g., vacation): ").strip()
    if not base_name:
        print("Base name cannot be empty.")
        return

    ext = input("File extension to rename (e.g., .jpg, .txt): ").strip().lower()
    if not ext.startswith("."):
        ext = "." + ext

    # Find matching files
    files = [f for f in os.listdir(folder) if f.lower().endswith(ext)]
    
    if not files:
        print(f"No files ending with '{ext}' found in {folder}.")
        return

    print(f"\nFound {len(files)} files to rename.")
    
    # Preview the first few
    print("\nPreview:")
    for i, filename in enumerate(files[:3], 1):
        print(f"  {filename} -> {base_name}_{i}{ext}")
    if len(files) > 3:
        print("  ...")

    confirm = input("\nProceed with rename? (yes/no): ").strip().lower()
    if confirm not in ("yes", "y"):
        print("Cancelled.")
        return

    # Rename
    for i, filename in enumerate(files, 1):
        old_path = os.path.join(folder, filename)
        new_name = f"{base_name}_{i}{ext}"
        new_path = os.path.join(folder, new_name)
        
        try:
            os.rename(old_path, new_path)
            print(f"Renamed: {filename} -> {new_name}")
        except FileExistsError:
            print(f"Skipped {filename}: '{new_name}' already exists.")
        except Exception as e:
            print(f"Failed to rename {filename}: {e}")

    print("\nDone!")


main()