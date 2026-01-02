import socket

def port_tara(ip, start_port, end_port):
    print(f"\n[+] {ip} adresi taranıyor...")
    print(f"[+] Port aralığı: {start_port} - {end_port}\n")

    for port in range(start_port, end_port + 1):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)
            sonuc = s.connect_ex((ip, port))
            if sonuc == 0:
                print(f"[OPEN] Port {port}")
            s.close()
        except KeyboardInterrupt:
            print("\n[!] Tarama durduruldu.")
            break
        except socket.error:
            print("[!] Sunucuya ulaşılamıyor.")
            break

def main():
    print("=== Basit Python Port Tarayıcı ===")

    ip = input("Hedef IP adresini gir: ")

    try:
        start_port = int(input("Başlangıç portu: "))
        end_port = int(input("Bitiş portu: "))
    except ValueError:
        print("[!] Portlar sayı olmalıdır!")
        return

    if start_port < 1 or end_port > 65535 or start_port > end_port:
        print("[!] Geçersiz port aralığı!")
        return

    port_tara(ip, start_port, end_port)

if __name__ == "__main__":
    main()
