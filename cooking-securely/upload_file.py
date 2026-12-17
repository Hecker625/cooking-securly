from tkinter import filedialog
import os
import shutil

# Open a single file and return its path
HTML_FILE = filedialog.askopenfilename(title="Select a File", filetypes=[("HTML files", "*.html")])

directory = os.path.abspath("templates")
for filename in os.listdir(directory):
   file_path = os.path.join(directory, filename)
   if os.path.isfile(file_path): # Check if it's a file
       os.remove(file_path)

print("File Loaded")
shutil.copy(HTML_FILE, directory)