searchWindowSize = 0
previewWindowSize = 0

def longest_common_substring(s1, s2):
    maxLongest = 0
    offset = 0
    for i in range(0, len(s1)):
        longest = 0
        if ((i == len(s1) - len(s2) - 2)):
            break
        for j in range(0, len(s2)):
            if (i+j < len(s1)):
                if s1[i+j] == s2[j]:
                    longest = longest + 1
                    if (maxLongest < longest):
                        maxLongest = longest
                        offset = i
                else:
                    break
            else:
                break
    return maxLongest, offset

def decode_lz77(encodedNumbers, encodedSizes, encodedLetters):
    i = 0
    decodedString = []
    while i < len(encodedNumbers):
        if (encodedNumbers[i] == 0):
            decodedString.append(encodedLetters[i])
        else:
            currentSize = len(decodedString)
            for j in range(0, encodedSizes[i]):
                decodedString.append(decodedString[currentSize-encodedNumbers[i]+j])
            decodedString.append(encodedLetters[i])
        i = i+1
    return decodedString


def calculate_text_length_in_bits(text):
    return len(text) * 16


def decodeLZ77(encoded_text):
    decoded_text = ""  # Создаем переменную для хранения декодированного текста
    current_tuple = None  # Инициализируем переменную для хранения текущего кортежа

    for line in encoded_text:
        line = line.strip()
        if line.startswith('(') and line.endswith(')'):
            # Если строка содержит полный кортеж
            current_tuple = eval(line)  # Преобразуем строку в кортеж
            offset, length, char = current_tuple  # Распаковываем кортеж
            if offset == 0:
                decoded_text += char  # Если смещение равно 0, добавляем символ в декодированный текст
            else:
                start = len(decoded_text) - offset  # Вычисляем начальную позицию для копирования
                end = start + length  # Вычисляем конечную позицию для копирования
                decoded_text += decoded_text[start:end] + char  # Копируем часть текста и добавляем символ
        elif current_tuple is not None:
            # Если строка содержит продолжение предыдущего кортежа
            current_tuple += eval(line)  # Добавляем данные из строки к текущему кортежу
            offset, length, char = current_tuple  # Распаковываем кортеж
            start = len(decoded_text) - offset  # Вычисляем начальную позицию для копирования
            end = start + length  # Вычисляем конечную позицию для копирования
            decoded_text += decoded_text[start:end] + char  # Копируем часть текста и добавляем символ

    return decoded_text



def main(input_file, output_file):
    with open(input_file, 'r', encoding='utf-8') as file:
        encoded_text = file.readlines()

    decoded_text = decodeLZ77(encoded_text)

    decoded_lz77_text_length = len(decoded_text) * 8
    #print(f"Длина текста, декодированного алгоритмом LZ77: {decoded_lz77_text_length} бит")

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
        # Find the position of the end-of-text marker ('$') in the original BWT
        original_end_marker_position = bwt_arr.index('$')
    except ValueError:
        original_end_marker_position = 0

    # Create arr dynamically based on the characters present in bwt_arr
    unique_chars = sorted(set(bwt_arr))
    arr = {char: [] for char in unique_chars}

    for i in range(len_bwt):
        arr[bwt_arr[i]].append(i)

    l_shift = [0] * len_bwt

    for i in range(len_bwt):
        l_shift[i] = arr[sorted_bwt[i]].pop(0)

    decoded = [''] * len_bwt
    x = original_end_marker_position  # Start decoding from the original end-of-text marker position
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
    #print(f"Длина текста, декодированного алгоритмом Барроуза-Уиллера: {decoded_length_bits} бит")
    print(f"Длина декодированного текста: {decoded_length_bits} бит")

    decoded_str_without_marker = decoded_str.replace('$', '')

    with open(output_file, 'w', encoding='utf-8') as file:
        file.write(decoded_str_without_marker[::-1])


if __name__ == "__main__":
    input1_file = 'mumu_encoding_LZ77.txt'
    input2_file = 'mumu_decoding_LZ77.txt'
    output_file = 'mumu_decoding.txt'

    main(input1_file, input2_file)
    decode_and_write(input2_file, output_file)

    print("Декодированный текст был записан в файл", output_file)
