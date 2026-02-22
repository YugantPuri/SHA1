def ascii_to_binary(text):
    binary_list = [format(ord(char), '08b') for char in text]
    return ''.join(binary_list)


input_string = "Hello"
binary_output = ascii_to_binary(input_string)


init_bin_length = len(binary_output)

rem_len = 448 - init_bin_length

if rem_len > 0:
    binary_output += '1'
    for x in range(rem_len - 1):
        binary_output += '0'

binary_string = format(init_bin_length, 'b')
binary_string_length = len(binary_string)
rem_bin_string_length = 64 - binary_string_length


add = ''

for x in range(rem_bin_string_length):
    add += '0'

final_block = binary_output + add + binary_string

print(final_block)
print(len(final_block))

