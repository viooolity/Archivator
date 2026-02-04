import tkinter as tk
from tkinter import filedialog

def calculate_text_length_in_bits(text):
    return len(text) * 16

def decodeLZ77(encoded_text):
    decoded_text = ""
    current_tuple = None

    for line in encoded_text:
        line = line.strip()
        if line.startswith('(') and line.endswith(')'):
            # Complete tuple on a single line
            current_tuple = eval(line)
            offset, length, char = current_tuple
            if offset == 0:
                decoded_text += char
            else:
                start = len(decoded_text) - offset
                end = start + length
                decoded_text += decoded_text[start:end] + char
        elif current_tuple is not None:
            # Continue tuple from the previous line
            current_tuple += eval(line)
            offset, length, char = current_tuple
            start = len(decoded_text) - offset
            end = start + length
            decoded_text += decoded_text[start:end] + char

    return decoded_text

def main(input_file, output_file):
    with open(input_file, 'r', encoding='utf-8') as file:
        encoded_text = file.readlines()

    decoded_text = decodeLZ77(encoded_text)

    decoded_lz77_text_length = len(decoded_text) * 8

    with open(output_file, 'w', encoding='utf-8') as file:
        file.write(decoded_text)

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def addAtLast(head, nn):
    if head is None:
        head = nn
        return head
    temp = head
    while temp.next is not None:
        temp = temp.next
    temp.next = nn
    return head

def computeLShift(head, index, l_shift):
    l_shift[index] = head.data
    head = head.next

def cmpfunc(a, b):
    return ord(a) - ord(b)

def invert(bwt_arr):
    len_bwt = len(bwt_arr)
    sorted_bwt = sorted(bwt_arr)

    try:
        original_end_marker_position = bwt_arr.index('$')
    except ValueError:
        original_end_marker_position = 0

    unique_chars = sorted(set(bwt_arr))
    arr = {char: [] for char in unique_chars}

    for i in range(len_bwt):
        arr[bwt_arr[i]].append(i)

    l_shift = [0] * len_bwt

    for i in range(len_bwt):
        l_shift[i] = arr[sorted_bwt[i]].pop(0)

    decoded = [''] * len_bwt
    x = original_end_marker_position
    for i in range(len_bwt):
        x = l_shift[x]
        decoded[len_bwt - 1 - i] = bwt_arr[x]

    decoded_str = ''.join(decoded)

    return decoded_str

def decode_and_write(input_file, output_file):
    with open(input_file, 'r', encoding='utf-8') as file:
        bwt_arr = file.read().strip()

    decoded_str = invert(bwt_arr)

    decoded_length_bits = len(decoded_str) * 8

    decoded_str_without_marker = decoded_str.replace('$', '')

    with open(output_file, 'w', encoding='utf-8') as file:
        file.write(decoded_str_without_marker[::-1])

    print("Декодирование Барроуза-Уиллера завершено.")
    print("Декодированный текст записан в файл:", output_file)
    print("Длина декодированного текста:", decoded_length_bits, "бит")

def open_files():
    input1_file = 'mumu_encoding.txt'
    input2_file = 'mumu_decoding_LZ77.txt'
    output_file = 'mumu_decoding.txt'

    print("Начало декодирования...")

    decode_and_write(input1_file, input2_file)
    main(input2_file, output_file)

    print("Декодирование LZ77 завершено.")
    print("Декодированный текст был записан в файл", output_file)

    result_label.config(text="Декодированный текст был записан в файл " + output_file)


def browse_files():
    filename = filedialog.askopenfilename(initialdir="/", title="Select a File", filetypes=(("Text files", "*.txt"), ("all files", "*.*")))
    file_path.set(filename)

root = tk.Tk()
root.title("Text Decoder")

file_path = tk.StringVar()

frame = tk.Frame(root)
frame.pack(padx=10, pady=10)

file_label = tk.Label(frame, text="Выберите файл для декодирования:")
file_label.grid(row=0, column=0, sticky="w")

entry = tk.Entry(frame, textvariable=file_path, width=50)
entry.grid(row=1, column=0)

browse_button = tk.Button(frame, text="Обзор...", command=browse_files)
browse_button.grid(row=1, column=1)

decode_button = tk.Button(frame, text="Декодировать", command=open_files)
decode_button.grid(row=2, column=0)

result_label = tk.Label(frame, text="")
result_label.grid(row=3, column=0)

root.mainloop()
