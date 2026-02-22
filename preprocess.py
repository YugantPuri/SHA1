import math

def ascii_to_binary(text):
    binary_output = ""
    for i in range(len(text)):
        char = text[i]
        binary_char = format(ord(char), '08b')
        binary_output += binary_char
    return binary_output

input_string = "Hello"
binary_output = ascii_to_binary(input_string)

print("Binary:", binary_output)

BLOCK_SIZE = 512
block_array = []

message_length = len(binary_output)
num_blocks = int(math.ceil(message_length / BLOCK_SIZE))

pointer = 0

for i in range(num_blocks):
    block = ""
    for j in range(BLOCK_SIZE):
        if pointer < message_length:
            block += binary_output[pointer]
            pointer += 1
        else:
            break
    block_array.append(block)

last_block = block_array.pop()
last_block_length = len(last_block)

last_block += '1'
last_block_length += 1

zeros_to_add = 448 - (last_block_length % BLOCK_SIZE)

if zeros_to_add > 0:
    for i in range(zeros_to_add):
        last_block += '0'
else:
    for i in range(BLOCK_SIZE - last_block_length):
        last_block += '0'
    block_array.append(last_block)
    last_block = ""
    for i in range(448):
        last_block += '0'

binary_length = format(message_length, 'b')
for i in range(64 - len(binary_length)):
    last_block += '0'
last_block += binary_length

block_array.append(last_block)

print("\nTotal blocks after padding:", len(block_array))
for i in range(len(block_array)):
    print("Block", i + 1, "length:", len(block_array[i]))
    print(block_array[i])