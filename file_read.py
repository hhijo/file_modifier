def read_and_modify():
    # Ask the user for a filename
    filename = input("Enter the filename to read: ")

    try:
        # Try opening the input file
        with open(filename, "r") as infile:
            content = infile.read()

            # Modify the content (convert to uppercase)
            modified_content = content.upper()

            # Create an output filename
            output_filename = "modified_" + filename

            # Write modified content to new file
            with open(output_filename, "w") as outfile:
                outfile.write(modified_content)

            print(f"Successfully created '{output_filename}' with modified content.")

    except FileNotFoundError:
        print("Error: File not found. Please check the filename and try again.")
    except PermissionError:
        print("Error: You don't have permission to read this file.")
    except Exception as e:
        print(f"An unexpected error occured: {e}")


# Run the program
read_and_modify()                        