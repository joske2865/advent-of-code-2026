import os

def read_input_file(file_name):
    with open(os.path.join('inputs', file_name), 'r') as f:
        data = f.read()
        return data
    return None

def write_answer(file_name, answer):
    with open(os.path.join('answers', file_name), 'w') as f:
        f.write(str(answer))
