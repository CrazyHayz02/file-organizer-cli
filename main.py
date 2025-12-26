import argparse
from utils import organize_files

def show_menu():
    print("\nFile Organizer Menu")
    print("1. Enter directory path")
    print("2. Exit")

    choice = input("Select an option: ").strip()

    if choice == "1":
        return input("Enter directory path: ").strip()
    elif choice == "2":
        return None
    else:
        print("❌ Invalid choice.")
        return ""

def ask_continue():
    return input("\nOrganize another directory? (y/n): ").strip().lower() == "y"

def main():
    parser = argparse.ArgumentParser(description="Organize files by type")
    parser.add_argument(
        "directory",
        nargs="?",
        help="Path to target directory"
    )

    args = parser.parse_args()

    directory = args.directory

    while True:
        # If no directory yet, ask via menu
        if not directory:
            directory = show_menu()
            if directory is None:
                print("Goodbye!")
                break
            if directory == "":
                continue

        try:
            organize_files(directory)
            print(f"✅ Files organized successfully: {directory}")
        except ValueError as error:
            print(f"❌ {error}")

        # Ask if they want to continue
        if not ask_continue():
            print("Goodbye!")
            break

        # Reset so the menu is shown again
        directory = None

if __name__ == "__main__":
    main()
