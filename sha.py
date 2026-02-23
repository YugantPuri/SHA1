from functions import preprocess
from functions import left_rotate
from functions import block_processor
from functions import word_gen

def sha1_gen(str):
    blocks = preprocess(str)

    H0 = 0x67452301
    H1 = 0xEFCDAB89
    H2 = 0x98BADCFE
    H3 = 0x10325476
    H4 = 0xC3D2E1F0

    processed_blocks = block_processor(blocks)

    for block in processed_blocks:
        loop_words = word_gen(block)

        a = H0
        b = H1
        c = H2
        d = H3
        e = H4

        for i in range(80):
            if i <= 19:
                f = (b & c) | (((~b) & 0xFFFFFFFF) & d)
                k = 0x5A827999
            elif i <= 39:
                f = b ^ c ^ d
                k = 0x6ED9EBA1
            elif i <= 59:
                f = (b & c) | (b & d) | (c & d)
                k = 0x8F1BBCDC
            else:
                f = b ^ c ^ d
                k = 0xCA62C1D6

            temp = (left_rotate(a, 5) + f + e + k + loop_words[i]) & 0xFFFFFFFF
            e = d
            d = c
            c = left_rotate(b, 30)
            b = a
            a = temp

        H0 = (H0 + a) & 0xFFFFFFFF
        H1 = (H1 + b) & 0xFFFFFFFF
        H2 = (H2 + c) & 0xFFFFFFFF
        H3 = (H3 + d) & 0xFFFFFFFF
        H4 = (H4 + e) & 0xFFFFFFFF

    final_hash = (
        format(H0, '08x') +
        format(H1, '08x') +
        format(H2, '08x') +
        format(H3, '08x') +
        format(H4, '08x')
    )

    return final_hash