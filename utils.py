import binascii
import struct

def calculate_parity(data, parity_type='even'):
    """
    Calculates the parity bit for the given data string.
    parity_type: 'even' or 'odd'
    Returns: '0' or '1'
    """
    binary_data = ''.join(format(ord(c), '08b') for c in data)
    count_ones = binary_data.count('1')
    
    if parity_type == 'even':
        return '1' if count_ones % 2 != 0 else '0'
    else: # odd
        return '1' if count_ones % 2 == 0 else '0'

def calculate_2d_parity(data, cols=8):
    """
    Calculates 2D parity (row and column parity).
    Returns: A string representing the row parities and column parities.
    Format: "ROW_PARITIES|COL_PARITIES"
    """
    binary_data = ''.join(format(ord(c), '08b') for c in data)
    
    remainder = len(binary_data) % cols
    if remainder != 0:
        binary_data += '0' * (cols - remainder)
        
    rows = [binary_data[i:i+cols] for i in range(0, len(binary_data), cols)]
    

    row_parities = ''
    for row in rows:
        row_parities += '1' if row.count('1') % 2 != 0 else '0'
        

    col_parities = ''
    for i in range(cols):
        col_bits = [row[i] for row in rows]
        col_parities += '1' if col_bits.count('1') % 2 != 0 else '0'
        
    return f"{row_parities}|{col_parities}"

def calculate_crc(data, crc_type='crc32'):
    """
    Calculates CRC checksum.
    crc_type: 'crc16' or 'crc32'
    Returns: Hex string of the checksum.
    """
    data_bytes = data.encode('utf-8')
    if crc_type == 'crc32':
        crc = binascii.crc32(data_bytes) & 0xFFFFFFFF
        return format(crc, '08X')
    elif crc_type == 'crc16':
        crc = binascii.crc_hqx(data_bytes, 0)
        return format(crc, '04X')
    else:
        return "0"

def calculate_checksum(data):
    """
    Calculates Internet Checksum (16-bit one's complement sum).
    Returns: Hex string.
    """
    if len(data) % 2 == 1:
        data += "\0"
        
    s = 0
    for i in range(0, len(data), 2):
        w = (ord(data[i]) << 8) + (ord(data[i+1]))
        s += w
        
    s = (s >> 16) + (s & 0xffff)
    s += s >> 16
    s = ~s & 0xffff
    return format(s, '04X')

def hamming_encode(data):
    """
    Simple Hamming(7,4) encoding for demonstration.
    Encodes each 4 bits of data into 7 bits.
    Returns: Hex string representing the encoded binary stream.
    """

    binary_data = ''.join(format(ord(c), '08b') for c in data)
    

    while len(binary_data) % 4 != 0:
        binary_data += '0'
        
    encoded_bits = ''
    for i in range(0, len(binary_data), 4):
        d = binary_data[i:i+4]
        d_bits = [int(b) for b in d]
        
        p1 = d_bits[0] ^ d_bits[1] ^ d_bits[3]
        p2 = d_bits[0] ^ d_bits[2] ^ d_bits[3]
        p3 = d_bits[1] ^ d_bits[2] ^ d_bits[3]
        
        encoded_block = f"{p1}{p2}{d_bits[0]}{p3}{d_bits[1]}{d_bits[2]}{d_bits[3]}"
        encoded_bits += encoded_block
        
    while len(encoded_bits) % 4 != 0:
        encoded_bits += '0'
        
    hex_val = hex(int(encoded_bits, 2))[2:].upper()
    return hex_val

def hamming_check(data, received_code):
    """
    Verifies Hamming code.
    Re-encodes the data and compares with received_code.
    Note: Real Hamming correction would decode the received_code directly.
    For this assignment's structure (Data|Method|Control), we often just compare generated vs received control.
    However, Hamming is special as it embeds data.
    
    If the assignment implies sending "DATA|HAMMING|REDUNDANCY", then we calculate redundancy.
    But standard Hamming sends the ENTIRE encoded block.
    
    Given the prompt: "Hamming check bits are calculated... Redundancy bits are added".
    And the packet format: "DATA|METHOD|CONTROL_INFORMATION".
    
    If we send clear text DATA, the CONTROL_INFORMATION should be the redundancy bits or the full Hamming code of that data.
    Let's assume CONTROL_INFORMATION is the Hamming encoded version of the data (or just the parity bits).
    
    To keep it consistent with "Computed Check Bits" logic:
    We will generate the Full Hamming Code as the "Control Information".
    Client 2 will generate it again from the received DATA and compare.
    """
    calculated_code = hamming_encode(data)
    return calculated_code == received_code, calculated_code

