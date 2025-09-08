import pandas as pd

# Load the CSV file
file_name = "student_list_large.csv"  # Make sure this file is in your working directory
df = pd.read_csv(file_name)

# Add an empty Attendance column
df["Attendance"] = "Absent"

print("=== Smart Attendance Simulator ===")
print("Enter student names to mark as Present (type 'done' to finish):\n")

while True:
    name_input = input("Enter student name: ").strip()
    if name_input.lower() == "done":
        break

    # Find matching student (case-insensitive)
    match = df["Student_Name"].str.lower() == name_input.lower()
    
    if match.any():
        df.loc[match, "Attendance"] = "Present"
        print(f"Marked {name_input} as Present.")
    else:
        print(f"Name '{name_input}' not found in student list.")

# Save updated CSV
df.to_csv(file_name, index=False)
print("\nAttendance has been updated and saved to", file_name)
print("\nFinal Attendance Sheet:\n")
print(df)