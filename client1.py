import socket
import utils

SERVER_HOST = '127.0.0.1'
SERVER_PORT = 65432

def main():
    print("--- Client 1: Data Sender ---")
    while True:
        text = input("\nEnter text to send (or 'exit' to quit): ")
        if text.lower() == 'exit':
            break
            
        print("\nSelect Error Detection Method:")
        print("1. Parity Bit (Even)")
        print("2. Parity Bit (Odd)")
        print("3. 2D Parity")
        print("4. CRC-16")
        print("5. CRC-32")
        print("6. Hamming Code")
        print("7. Internet Checksum")
        
        choice = input("Enter choice (1-7): ")
        
        method_name = ""
        control_info = ""
        
        if choice == '1':
            method_name = "ParityEven"
            control_info = utils.calculate_parity(text, 'even')
        elif choice == '2':
            method_name = "ParityOdd"
            control_info = utils.calculate_parity(text, 'odd')
        elif choice == '3':
            method_name = "2DParity"
            control_info = utils.calculate_2d_parity(text)
        elif choice == '4':
            method_name = "CRC16"
            control_info = utils.calculate_crc(text, 'crc16')
        elif choice == '5':
            method_name = "CRC32"
            control_info = utils.calculate_crc(text, 'crc32')
        elif choice == '6':
            method_name = "Hamming"
            control_info = utils.hamming_encode(text)
        elif choice == '7':
            method_name = "Checksum"
            control_info = utils.calculate_checksum(text)
        else:
            print("Invalid choice.")
            continue
            
        packet = f"{text}|{method_name}|{control_info}"
        print(f"Sending Packet: {packet}")
        
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.connect((SERVER_HOST, SERVER_PORT))
                s.sendall(packet.encode('utf-8'))
                print("Packet sent successfully.")
        except ConnectionRefusedError:
            print("Error: Could not connect to Server. Is it running?")

if __name__ == "__main__":
    main()
