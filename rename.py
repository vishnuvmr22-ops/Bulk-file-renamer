import os

folder = "Textfiles"

if not os.path.isdir(folder):
    print(f"The folder '{folder}' does not exist in the current directory.")
    exit()
else:
    count = 1
    new_paths = []
    old_paths = []
    rename_count = 0    
    files = os.listdir(folder)

    if len(files) == 0:
        print(f"The folder '{folder}' is empty.")
        exit()
    else:
        file_name = input("Enter the new name for the files: ")
        prefix = input("Enter the prefix for the files: ")

        for file in files:
            extension = os.path.splitext(file)[1]

            if extension.lower() in [".png",".jpg",".jpeg"]:
                new_name = f"{prefix}_{file_name}_{count:03}{extension}"
                old_paths.append(os.path.join(folder, file))
                new_paths.append(os.path.join(folder, new_name))

                print(f"Renaming '{file}' -> '{new_name}'")
             

                

                count += 1
    print("If you want to rename the file, press 'y' or 'Y', otherwise press any other key to skip.")

    choice = input("Enter your choice: ")            
                
    if choice.lower() == "y":
        for index in range(len(old_paths)):
            os.rename(old_paths[index], new_paths[index])
            rename_count += 1
        print(f"{rename_count} Files renamed successfully.")
    else:
         print("Operation canceled.")
print("="*50)
print("Renamed Summary:")
print("="*50)
print(f"  Total files:{len(files)}")
print(f" Renamed files:{rename_count}")
print(f" Unchanged files:{len(files)-rename_count}")
print("="*50)