import pickle

searchWindowSize = 100
previewWindowSize = 1000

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

    print(f"Длина исходного текста: {original_length_bits} бит")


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

def encode_lz77(text, searchWindowSize, previewWindowSize):
    encodedNumbers = []
    encodedSizes = []
    encodedLetters = []
    i = 0
    while i < len(text):
        if i < previewWindowSize:
            encodedNumbers.append(0)
            encodedSizes.append(0)
            encodedLetters.append(text[i])
            i = i + 1
        else:
            previewString = text[i:i+previewWindowSize]
            searchWindowOffset = 0
            if (i < searchWindowSize):
                searchWindowOffset = i
            else:
                searchWindowOffset = searchWindowSize
            searchString = text[i - searchWindowOffset:i]
            result = longest_common_substring(searchString + previewString, previewString)
            nextLetter = ''
            if (result[0] == len(previewString)):
                if (i + result[0] == len(text)):
                    nextLetter = ''
                else:
                    nextLetter = text[i+previewWindowSize]
            else:
                nextLetter = previewString[result[0]]
            if (result[0] == 0):
                encodedNumbers.append(0)
                encodedSizes.append(0)
                encodedLetters.append(nextLetter)
            else:
                encodedNumbers.append(searchWindowOffset - result[1])
                encodedSizes.append(result[0])
                encodedLetters.append(nextLetter)
            i = i + result[0] + 1
    return encodedNumbers, encodedSizes, encodedLetters


if __name__ == "__main__":
    input_file = 'mumu.txt'
    output_file = 'mumu_encoding.txt'
    output_file1 = 'mumu_encoding_LZ77.txt'
    BWT_encode(input_file, output_file)
    with open(output_file, 'r', encoding='utf-8') as f:
        bwt_encoded_text = f.read()
    encoded_numbers, encoded_sizes, encoded_letters = encode_lz77(bwt_encoded_text, searchWindowSize, previewWindowSize)
    with open(output_file1, 'wb') as output_file:
        pickle.dump((encoded_numbers, encoded_sizes, encoded_letters), output_file)
    print("Кодированный текст был записан в файл", output_file1)
