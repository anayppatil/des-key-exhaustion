from des import des_encrypt_block, des_decrypt_block

def triple_des_encrypt(pt, k1, k2, k3, rounds=16):
    x1 = des_encrypt_block(pt, k1, rounds)
    x2 = des_decrypt_block(x1, k2, rounds)
    x3 = des_encrypt_block(x2, k3, rounds)
    return x3


def triple_des_decrypt(ct, k1, k2, k3, rounds=16):
    x1 = des_decrypt_block(ct, k3, rounds)
    x2 = des_encrypt_block(x1, k2, rounds)
    x3 = des_decrypt_block(x2, k1, rounds)
    return x3