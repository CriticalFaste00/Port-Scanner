import socket

hedef_ip = "127.0.0.1"

print(f"{hedef_ip} adresi taranıyor...")

for port in range(1, 1025):
    soket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    soket.settimeout(0.1)
    sonuc = soket.connect_ex((hedef_ip, port))
    
    if sonuc == 0:
        print(f"[+] Port {port} AÇIK!")
        
    soket.close()

print("Tarama tamamlandı.")
