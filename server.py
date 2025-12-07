import socket
import random
import time

HOST = '127.0.0.1'
LISTEN_PORT = 65432
DEST_PORT = 65433

def inject_error(data_part):
    """
    Applies a random error injection method to the data part.
    Returns the corrupted data and the name of the error injected.
    """
    methods = [
        "Bit Flip",
        "Character Substitution",
        "Character Deletion",
        "Random Character Insertion",
        "Character Swapping",
        "Multiple Bit Flips",
        "Burst Error",
        "None" 
    ]
    
    method = random.choice(methods)
    
    if method == "None":
        return data_part, "None"
        
    corrupted_data = list(data_part)
    if not corrupted_data:
        return data_part, "None"

    if method == "Bit Flip":
        idx = random.randint(0, len(corrupted_data) - 1)
        char_code = ord(corrupted_data[idx])
        bit_idx = random.randint(0, 7)
        corrupted_data[idx] = chr(char_code ^ (1 << bit_idx))
        
    elif method == "Character Substitution":
        idx = random.randint(0, len(corrupted_data) - 1)
        corrupted_data[idx] = chr(random.randint(33, 126))
        
    elif method == "Character Deletion":
        if len(corrupted_data) > 0:
            idx = random.randint(0, len(corrupted_data) - 1)
            del corrupted_data[idx]
            
    elif method == "Random Character Insertion":
        idx = random.randint(0, len(corrupted_data))
        corrupted_data.insert(idx, chr(random.randint(33, 126)))
        
    elif method == "Character Swapping":
        if len(corrupted_data) >= 2:
            idx = random.randint(0, len(corrupted_data) - 2)
            corrupted_data[idx], corrupted_data[idx+1] = corrupted_data[idx+1], corrupted_data[idx]
            
    elif method == "Multiple Bit Flips":
        num_flips = random.randint(2, 5)
        for _ in range(num_flips):
            if not corrupted_data: break
            idx = random.randint(0, len(corrupted_data) - 1)
            char_code = ord(corrupted_data[idx])
            bit_idx = random.randint(0, 7)
            corrupted_data[idx] = chr(char_code ^ (1 << bit_idx))
            
    elif method == "Burst Error":
        if len(corrupted_data) >= 3:
            start_idx = random.randint(0, len(corrupted_data) - 3)
            length = random.randint(3, min(8, len(corrupted_data) - start_idx))
            for i in range(start_idx, start_idx + length):
                char_code = ord(corrupted_data[i])
                corrupted_data[i] = chr(char_code ^ 0xFF) 

    return "".join(corrupted_data), method

def start_server():
    print(f"Server listening on {HOST}:{LISTEN_PORT}")
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s_listen:
        s_listen.bind((HOST, LISTEN_PORT))
        s_listen.listen()
        
        while True:
            conn, addr = s_listen.accept()
            with conn:
                print(f"Connected by {addr}")
                data = conn.recv(4096).decode('utf-8')
                if not data:
                    continue
                
                print(f"Received packet: {data}")
                
                try:
                    parts = data.split('|')
                    if len(parts) >= 3:
                        payload = parts[0]
                        method = parts[1]
                        control = parts[2]
                        
                        print(f"Original Data: {payload}")
                        
                        corrupted_payload, error_type = inject_error(payload)
                        print(f"Injected Error: {error_type}")
                        print(f"Corrupted Data: {corrupted_payload}")
                        
                        new_packet = f"{corrupted_payload}|{method}|{control}"
                        
                        try:
                            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s_send:
                                s_send.connect((HOST, DEST_PORT))
                                s_send.sendall(new_packet.encode('utf-8'))
                                print(f"Forwarded to Client 2: {new_packet}")
                        except ConnectionRefusedError:
                            print("Client 2 is not running.")
                            
                except Exception as e:
                    print(f"Error processing packet: {e}")

if __name__ == "__main__":
    start_server()
