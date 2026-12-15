import os
import shutil
import logging

# Create log file
logging.basicConfig(
    filename="automation.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

def organize_files():
    folder = input("Enter folder path: ")

    try:
        if not os.path.isdir(folder):
            print("Invalid folder path!")
            return

        for filename in os.listdir(folder):
            file_path = os.path.join(folder, filename)

            if os.path.isfile(file_path):
                extension = os.path.splitext(filename)[1][1:].lower()

                if not extension:
                    extension = "Others"

                new_folder = os.path.join(folder, extension)

                os.makedirs(new_folder, exist_ok=True)

                destination = os.path.join(new_folder, filename)

                if os.path.exists(destination):
                    print("File already exists:", filename)
                    continue

                shutil.move(file_path, destination)

                logging.info("Moved %s to %s", filename, new_folder)
                print("Moved:", filename, "to", extension)

        print("File organization completed!")

    except PermissionError:
        print("Permission denied!")
        logging.error("Permission denied")

    except OSError as error:
        print("Error:", error)
        logging.error("Error: %s", error)

organize_files()import os
import shutil
import logging

# Create log file
logging.basicConfig(
    filename="automation.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

def organize_files():
    folder = input("Enter folder path: ")

    try:
        if not os.path.isdir(folder):
            print("Invalid folder path!")
            return

        for filename in os.listdir(folder):
            file_path = os.path.join(folder, filename)

            if os.path.isfile(file_path):
                extension = os.path.splitext(filename)[1][1:].lower()

                if not extension:
                    extension = "Others"

                new_folder = os.path.join(folder, extension)

                os.makedirs(new_folder, exist_ok=True)

                destination = os.path.join(new_folder, filename)

                if os.path.exists(destination):
                    print("File already exists:", filename)
                    continue

                shutil.move(file_path, destination)

                logging.info("Moved %s to %s", filename, new_folder)
                print("Moved:", filename, "to", extension)

        print("File organization completed!")

    except PermissionError:
        print("Permission denied!")
        logging.error("Permission denied")

    except OSError as error:
        print("Error:", error)
        logging.error("Error: %s", error)

organize_files()
