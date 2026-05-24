import os
import secrets
import string

def random_filename(size=8):
    symbols = string.ascii_letters + string.digits
    return ''.join(secrets.choice(symbols) for _ in range(size)) + '.txt'

def produce_files(folder_path, num_files=10):
    os.makedirs(folder_path, exist_ok=True)

    file_locations = []
    for _ in range(num_files):
        fname = random_filename()
        full_filepath = os.path.join(folder_path, fname)

        open(full_filepath, 'a').close()

        file_locations.append(os.path.abspath(full_filepath))

    return file_locations

output_folder = "random_f"

file_paths = produce_files(output_folder)

for path in file_paths:
    print(path)