import socket
import utils

HOST = '127.0.0.1'
LISTEN_PORT = 65433

def main():
    print(f"--- Client 2: Receiver ---")
    print(f"Listening on {HOST}:{LISTEN_PORT}")
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s_listen:
        s_listen.bind((HOST, LISTEN_PORT))
        s_listen.listen()
        
        while True:
            conn, addr = s_listen.accept()
            with conn:
                print(f"\nConnected by {addr}")
                data = conn.recv(4096).decode('utf-8')
                if not data:
                    continue
                
                print(f"Raw Packet: {data}")
                
                try:
                    parts = data.split('|')
                    if len(parts) >= 3:
                        payload = parts[0]
                        method = parts[1]
                        received_control = parts[2]
                        
                        computed_control = ""
                        
                        if method == "ParityEven":
                            computed_control = utils.calculate_parity(payload, 'even')
                        elif method == "ParityOdd":
                            computed_control = utils.calculate_parity(payload, 'odd')
                        elif method == "2DParity":
                            computed_control = utils.calculate_2d_parity(payload)
                        elif method == "CRC16":
                            computed_control = utils.calculate_crc(payload, 'crc16')
                        elif method == "CRC32":
                            computed_control = utils.calculate_crc(payload, 'crc32')
                        elif method == "Hamming":
                            computed_control = utils.hamming_encode(payload)
                        elif method == "Checksum":
                            computed_control = utils.calculate_checksum(payload)
                        else:
                            print(f"Unknown Method: {method}")
                            continue
                            
                        print(f"Received Data      : {payload}")
                        print(f"Method             : {method}")
                        print(f"Sent Check Bits    : {received_control}")
                        print(f"Computed Check Bits: {computed_control}")
                        
                        if received_control == computed_control:
                            print("Status             : DATA CORRECT")
                        else:
                            print("Status             : DATA CORRUPTED")
                            
                except Exception as e:
                    print(f"Error processing packet: {e}")

if __name__ == "__main__":
    main()
