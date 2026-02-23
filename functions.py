import math

def ascii_to_binary(text):
    binary_output = ""
    for i in range(len(text)):
        char = text[i]
        binary_char = format(ord(char), '08b')
        binary_output += binary_char
    return binary_output

def preprocess(input_string):
    binary_output = ascii_to_binary(input_string)
    
    block_size = 512
    block_array = []
    
    message_length = len(binary_output)
    num_blocks = int(math.ceil(message_length / block_size))
    
    pointer = 0
    for i in range(num_blocks):
        block = ""
        for j in range(block_size):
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
    
    zeros_to_add = 448 - (last_block_length % block_size)
    
    if zeros_to_add > 0:
        for i in range(zeros_to_add):
            last_block += '0'
    else:
        for i in range(block_size - last_block_length):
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
    
    return block_array


def left_rotate(x, n):
    return ((x << n) | (x >> (32 - n))) & 0xFFFFFFFF

def block_processor(blocks):
    processed_blocks = []

    for block in blocks:
        words = []
        for i in range(0, 512, 32):
            word_string = block[i:i+32]
            word_int = int(word_string, 2)
            words.append(word_int)
        processed_blocks.append(words)

    return processed_blocks

def word_gen(block):
    loop_words = block[:]
    for i in range(16, 80):
        res = loop_words[i - 3] ^ loop_words[i - 8] ^ loop_words[i - 14] ^ loop_words[i - 16]
        res = left_rotate(res, 1)
        loop_words.append(res)
    return loop_words