def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
    return file_contents

def get_words(path_to_file):
    words = get_book_text(path_to_file).split()
    count = 0
    for word in words:
        count += 1
    return count

def get_chars(path_to_file):
    text = get_book_text(path_to_file).replace(" ", "").lower()
    dict_char = {}
    char_to_count = []
    count = 0
    for char in text:
        if char.isalpha():
            char_to_count.append(char)

    for i in char_to_count:
        if i not in dict_char:
            dict_char[i] = 0
        dict_char[i] += 1
    return dict_char

def sort_on(e):
    return e["num"]

def get_dict_list(dictionary):
    dict_list = []
    for i in dictionary:
        dict_key = i
        dict_value = dictionary[i]
        dict_list.append({"char": dict_key, "num": dict_value})

    dict_list.sort(reverse=True, key=sort_on)

    for i in dict_list:
        print(f"{i["char"]}: {i["num"]}")
