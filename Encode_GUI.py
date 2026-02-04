import pickle
import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox

DEFAULT_INPUT_FILE = 'mumu.txt'
DEFAULT_OUTPUT_FILE_LZ77 = 'mumu_encoding_LZ77.txt'
DEFAULT_OUTPUT_FILE_BWT = 'mumu_encoding.txt'

def compute_suffix_array(input_text):
    len_text = len(input_text)
    suff = [(i, input_text[i:]) for i in range(len_text)]
    suff.sort(key=lambda x: x[1])
    suffix_arr = [i for i, _ in suff]
    return suffix_arr


def find_last_char(input_text, suffix_arr):
    n = len(suffix_arr)
    bwt_arr = ""
    for i in range(n):
        j = suffix_arr[i] - 1
        if j < 0:
            j = j + n
        bwt_arr += input_text[j]
    return bwt_arr


def BWT_encode(input_file, output_file):
    with open(input_file, 'r', encoding='utf-8') as file:
        input_text = file.read().strip()

    input_text += '$'

    suffix_arr = compute_suffix_array(input_text)
    bwt_arr = find_last_char(input_text, suffix_arr)

    with open(output_file, 'w', encoding='utf-8') as file:
        file.write(bwt_arr)

    original_length_bits = len(input_text) * 8  # Assuming 8 bits per character

    encoded_length_bits = len(bwt_arr.encode('utf-8')) * 8

    # print(f"Длина исходного текста: {original_length_bits} бит")
    # print(f"Длина текста, закодированного алгоритмом Барроуза-Уиллера: {encoded_length_bits} бит")
    return original_length_bits


def longest_prefix_from(Left, Right):
    LongestPrefixLength = 0
    LongestPrefixPos = -1

    while 1:
        PrefixLength = LongestPrefixLength + 1
        if PrefixLength >= len(Right):
            break

        Prefix = Right[0: PrefixLength]
        PrefixPos = Left.find(Prefix)

        if PrefixPos == -1:
            break

        LongestPrefixLength = PrefixLength
        LongestPrefixPos = PrefixPos
    return (LongestPrefixLength, LongestPrefixPos)

def codeBufferLZ77(Buffer):
    Result = []
    CodePos = 0

    while CodePos < len(Buffer):
        Left = Buffer[0:CodePos]
        Right = Buffer[CodePos:]

        (PrefixLength, PrefixPos) = longest_prefix_from(Left, Right)

        if (PrefixLength == 0):
            # Each tuple: 32 bits (offset) + 32 bits (length) + 8 bits (character)
            Result.append((0, 0, Buffer[CodePos]))
            CodePos = CodePos + 1
        else:
            # Each tuple: 32 bits (offset) + 32 bits (length) + 8 bits (character)
            Result.append((CodePos - PrefixPos, PrefixLength, Buffer[CodePos + PrefixLength]))
            CodePos = CodePos + PrefixLength + 1  # Move to the next character after the matched substring
    return Result


def LZ77_encode(input_filename, output_filename, window_size):
    input_file = open(input_filename, 'r', encoding='utf-8')

    coded_text = []
    while 1:
        buffer = input_file.read(window_size)
        if buffer == '':
            break
        code = codeBufferLZ77(buffer)
        coded_text += code

    input_file.close()

    with open(output_filename, 'wb') as output_file:
        pickle.dump(coded_text, output_file)

    with open(output_filename, 'w', encoding='utf-8') as output_file:
        for item in coded_text:
            output_file.write(str(item) + '\n')

    encoded_text_size_bits = len(coded_text) * 8

    # print(f"Длина текста, закодированного алгоритмом LZ77: {encoded_text_size_bits} бит")
    return encoded_text_size_bits
    # print(f"Длина закодированного текста: {encoded_text_size_bits} бит")

# def browse_files():
#     filename = filedialog.askopenfilename(initialdir="/", title="Select a File",
#                                           filetypes=(("Text files", "*.txt"), ("All files", "*.*")))
#     if filename:
#         input_entry.delete(0, tk.END)
#         input_entry.insert(0, filename)

def encode_files():
    input_file = DEFAULT_INPUT_FILE
    output_file = DEFAULT_OUTPUT_FILE_BWT
    output_file1 = DEFAULT_OUTPUT_FILE_LZ77
    try:
        LZ77_encode(input_file, output_file1, 100)
        BWT_encode(output_file1, output_file)
        messagebox.showinfo("Success", "Кодированный текст был записан в файл: " + output_file +
                            "\nДлина текста, закодированного алгоритмом LZ77: " + str(LZ77_encode(input_file, output_file1, 100)) + " бит" +
                            "\nДлина исходного текста: " + str(BWT_encode(output_file1, output_file)) + " бит")
    except Exception as e:
        messagebox.showerror("Error", str(e))

app = tk.Tk()
app.title("Архиватор")
app.geometry("400x200")

output_label_lz77 = tk.Label(app, text="Выходной файл для LZ77:")
output_label_lz77.pack()

output_entry_lz77 = tk.Entry(app, width=50)
output_entry_lz77.pack()
output_entry_lz77.insert(0, DEFAULT_OUTPUT_FILE_LZ77)

output_label = tk.Label(app, text="Выходной файл для BWT:")
output_label.pack()

output_entry = tk.Entry(app, width=50)
output_entry.pack()
output_entry.insert(0, DEFAULT_OUTPUT_FILE_BWT)

encode_button = tk.Button(app, text="Закодировать", command=encode_files)
encode_button.pack()

app.mainloop()