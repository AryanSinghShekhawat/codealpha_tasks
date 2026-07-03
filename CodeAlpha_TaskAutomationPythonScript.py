import re
import os

def extract_emails(source_filename, output_filename):
    # Regular expression pattern for matching standard email addresses
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    
    # Check if the source file actually exists before trying to open it
    if not os.path.exists(source_filename):
        print(f"❌ Error: The file '{source_filename}' was not found.")
        print("Please create it and add some text containing email addresses first!")
        return

    print(f"🔍 Reading through '{source_filename}'...")
    
    try:
        # Read the content of the source file
        with open(source_filename, 'r', encoding='utf-8') as file:
            content = file.read()
        
        # Find all substrings that match the email pattern
        found_emails = re.findall(email_pattern, content)
        
        if not found_emails:
            print("⚠️ No email addresses were found in the file.")
            return
        
        # Remove duplicate emails by converting the list to a set, then sorting it
        unique_emails = sorted(list(set(found_emails)))
        
        # Write the unique emails to the output file
        with open(output_filename, 'w', encoding='utf-8') as file:
            for email in unique_emails:
                file.write(email + '\n')
                
        print(f"✅ Success! Extracted {len(unique_emails)} unique email(s).")
        print(f"📂 Saved results directly to '{output_filename}'.")

    except Exception as e:
        print(f"An error occurred while processing the files: {e}")

if __name__ == "__main__":
    # Define your file names
    input_file = "raw_text.txt"
    output_file = "extracted_emails.txt"
    
    # Optional: Automatically create a dummy input file for testing if it doesn't exist
    if not os.path.exists(input_file):
        with open(input_file, 'w', encoding='utf-8') as f:
            f.write("Hello! Contact support@example.com or admin.office@university.edu for help.\n")
            f.write("Do not send spam to fake_email@com. Missing standard domains won't match.\n")
            f.write("Another duplicate mention of support@example.com here.")
        print(f"ℹ️ Created a temporary '{input_file}' file for you to test with.")

    # Run the automation script
    extract_emails(input_file, output_file)