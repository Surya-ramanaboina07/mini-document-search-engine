import os
import shutil
import sys

DOCS_DIR = "search_documents"

DOCUMENT_EXTENSIONS = {
    ".txt", ".pdf", ".doc", ".docx",
    ".csv", ".json", ".xml", ".html",
    ".htm", ".md", ".py", ".java",
    ".c", ".cpp", ".js", ".css"
}


def initialize_folder():
    os.makedirs(DOCS_DIR, exist_ok=True)


def create_document():
    filename = input("Enter file name (example: sample.txt): ").strip()

    if not filename:
        print("File name cannot be empty!\n")
        return

    if not filename.lower().endswith(".txt"):
        filename += ".txt"

    filepath = os.path.join(DOCS_DIR, filename)

    try:
        content = input("Enter document content: ")

        with open(filepath, "w", encoding="utf-8") as file:
            file.write(content)

        print(f" File '{filename}' created successfully!\n")

    except Exception as e:
        print(f"Error creating file: {e}\n")


def get_search_roots():
    roots = []

    if sys.platform.startswith("win"):
        for drive in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            drive_path = f"{drive}:\\"

            if os.path.exists(drive_path):
                roots.append(drive_path)
    else:
        roots.append("/")

    return roots


def find_and_import_from_device():
    print("\n========================================")
    print("      SEARCH DOCUMENTS ON DEVICE")
    print("========================================")

    search_name = input(
        "Enter filename or part of filename (example: notes): "
    ).strip()

    if not search_name:
        print(" Filename cannot be empty!\n")
        return

    roots = get_search_roots()

    if not roots:
        print("No drives found.\n")
        return

    print("\nAvailable search locations:")

    for root in roots:
        print(f"  • {root}")

    print("\n Searching your device...")
    print("This may take some time depending on the number of files.\n")

    matches = []
    search_name = search_name.lower()

    for search_root in roots:

        for root, dirs, files in os.walk(
            search_root,
            topdown=True,
            onerror=lambda error: None
        ):

            dirs[:] = [
                d for d in dirs
                if d != DOCS_DIR
            ]

            for file in files:

                filename_lower = file.lower()

                if search_name in filename_lower:

                    full_path = os.path.join(root, file)

                    if os.path.isfile(full_path):
                        matches.append(full_path)

                        if len(matches) >= 20:
                            break

            if len(matches) >= 20:
                break

        if len(matches) >= 20:
            break

    if not matches:
        print("\n No matching files were found on your device.\n")
        return

    print("\n========================================")
    print("       MATCHING FILES FOUND")
    print("========================================")

    for index, path in enumerate(matches, start=1):
        print(f"{index}. {path}")

    print("========================================")

    while True:
        selection = input(
            f"\nEnter file number (1-{len(matches)}) or C to cancel: "
        ).strip()

        if selection.lower() == "c":
            print(" Import cancelled.\n")
            return

        try:
            choice = int(selection)

            if 1 <= choice <= len(matches):
                source_path = matches[choice - 1]
                break
            else:
                print(" Invalid number.")

        except ValueError:
            print(" Please enter a valid number.")

    filename = os.path.basename(source_path)
    destination_path = os.path.join(DOCS_DIR, filename)

    if os.path.exists(destination_path):

        name, extension = os.path.splitext(filename)
        counter = 1

        while os.path.exists(destination_path):
            new_filename = f"{name}_{counter}{extension}"
            destination_path = os.path.join(
                DOCS_DIR,
                new_filename
            )
            counter += 1

        filename = os.path.basename(destination_path)

    try:
        shutil.copy2(source_path, destination_path)

        print("\n File imported successfully!")
        print(f"Source      : {source_path}")
        print(f"Imported as : {filename}")
        print(f"Saved in    : {DOCS_DIR}\n")

    except PermissionError:
        print(" Permission denied. Cannot copy this file.\n")

    except Exception as e:
        print(f" Error importing file: {e}\n")


def list_documents():
    if not os.path.exists(DOCS_DIR):
        print("No documents found.\n")
        return []

    files = []

    for filename in os.listdir(DOCS_DIR):

        filepath = os.path.join(DOCS_DIR, filename)

        if os.path.isfile(filepath):
            files.append(filename)

    if not files:
        print("No documents found in the folder.\n")
        return []

    print("\n========================================")
    print("        AVAILABLE DOCUMENTS")
    print("========================================")

    for index, filename in enumerate(files, start=1):
        print(f"{index}. {filename}")

    print("========================================\n")

    return files


def read_document(filepath):
    extension = os.path.splitext(filepath)[1].lower()

    if extension not in {
        ".txt", ".csv", ".json", ".xml",
        ".html", ".htm", ".md",
        ".py", ".java", ".c", ".cpp",
        ".js", ".css"
    }:
        return None

    try:
        with open(
            filepath,
            "r",
            encoding="utf-8",
            errors="ignore"
        ) as file:

            return file.read()

    except Exception:
        return None


def search_keyword():
    keyword = input(
        "Enter keyword to search: "
    ).strip().lower()

    if not keyword:
        print("Keyword cannot be empty!\n")
        return

    if not os.path.exists(DOCS_DIR):
        print("No documents available.\n")
        return

    found_matches = []

    for filename in os.listdir(DOCS_DIR):

        filepath = os.path.join(DOCS_DIR, filename)

        if not os.path.isfile(filepath):
            continue

        content = read_document(filepath)

        if content is None:
            continue

        content_lower = content.lower()

        if keyword in content_lower:
            count = content_lower.count(keyword)

            found_matches.append(
                (filename, count)
            )

    print("\n========================================")
    print(f"       SEARCH RESULTS FOR: {keyword}")
    print("========================================")

    if found_matches:

        for filename, count in found_matches:
            print(
                f" {filename} "
                f"(Occurrences: {count})"
            )

    else:
        print(" No matching documents found.")

    print("========================================\n")


def main_menu():
    initialize_folder()

    while True:

        print("========================================")
        print("       MINI DOCUMENT SEARCH ENGINE")
        print("========================================")
        print("1. Create New Document")
        print("2. Search & Import File From Device")
        print("3. List Imported Documents")
        print("4. Search Keyword in Documents")
        print("5. Exit")
        print("========================================")

        choice = input(
            "Select an option (1-5): "
        ).strip()

        if choice == "1":
            create_document()

        elif choice == "2":
            find_and_import_from_device()

        elif choice == "3":
            list_documents()

        elif choice == "4":
            search_keyword()

        elif choice == "5":
            print("\nExiting Mini Document Search Engine.")
            print("Goodbye!")
            break

        else:
            print(
                " Invalid option! "
                "Please enter a number between 1 and 5.\n"
            )


if __name__ == "__main__":
    main_menu()