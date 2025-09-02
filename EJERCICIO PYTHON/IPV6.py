import socket
import subprocess
import re

def inspeccionar_soporte_ipv6():
    print("¿Python tiene soporte incorporado para IPv6?:", socket.has_ipv6)
    ipv6_addr = {}

    try:
        resultado = subprocess.check_output("ipconfig", encoding='latin-1', errors='ignore')
        interfaces = resultado.split('\n')
        
        nombre_interfaz = None
        for linea in interfaces:
            linea = linea.strip()

            if "adaptador" in linea.lower():
                nombre_interfaz = linea.replace("Adaptador", "").replace("adaptador", "").strip(":").strip()
                nombre_interfaz = nombre_interfaz.replace('\xa0', ' ')  

            elif "IPv6" in linea and nombre_interfaz:
                match = re.search(r'([a-fA-F0-9:]{4,})', linea)
                if match:
                    ipv6 = match.group(1)
                    ipv6_addr[nombre_interfaz] = ipv6
                    print(f"🔌 Interfaz: {nombre_interfaz}")
                    print(f"   Dirección IPv6: {ipv6}")

    except Exception as e:
        print("Error al ejecutar ipconfig:", e)

    if ipv6_addr:
        print("✅ Se encontraron direcciones IPv6:")
        for iface, addr in ipv6_addr.items():
            print(f"   {iface}: {addr}")
    else:
        print("❌ No se encontraron interfaces con IPv6.")

if __name__ == '__main__':
    inspeccionar_soporte_ipv6()
