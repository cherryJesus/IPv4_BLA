import ipaddress


def halozat_elemzes_BLA(cim, prefix):
    ip = ipaddress.ip_address(cim)
    if ip.version != 4:
        raise ValueError("Csak IPv4-cím adható meg!")

    prefix = int(prefix)
    if prefix < 0 or prefix > 32:
        raise ValueError("A prefix 0 és 32 közötti szám legyen!")

    interfesz = ipaddress.ip_interface(f"{ip}/{prefix}")
    halozat = ipaddress.ip_network(str(interfesz), strict=False)

    if prefix < 31:
        elso = halozat.network_address + 1
        utolso = halozat.broadcast_address - 1
        darab = halozat.num_addresses - 2
        broadcast = str(halozat.broadcast_address)
    else:
        elso = halozat.network_address
        utolso = halozat.broadcast_address
        darab = halozat.num_addresses
        broadcast = "Nincs hagyományos broadcast"

    if ip in ipaddress.ip_network("10.0.0.0/8"):
        tipus = "Privát (RFC 1918)"
    elif ip in ipaddress.ip_network("172.16.0.0/12"):
        tipus = "Privát (RFC 1918)"
    elif ip in ipaddress.ip_network("192.168.0.0/16"):
        tipus = "Privát (RFC 1918)"
    elif ip.is_multicast:
        tipus = "Multicast"
    elif ip.is_global:
        tipus = "Globális"
    else:
        tipus = "Speciális / nem globális"

    eredmeny = f"IP-cím: {interfesz.ip}\n"
    eredmeny += f"Hálózati cím: {halozat.network_address}/{prefix}\n"
    eredmeny += f"Alhálózati maszk: {halozat.netmask}\n"
    eredmeny += f"Broadcast cím: {broadcast}\n"
    eredmeny += f"Első használható IP: {elso}\n"
    eredmeny += f"Utolsó használható IP: {utolso}\n"
    eredmeny += f"Használható címek száma: {darab}\n"
    eredmeny += f"Címtípus: {tipus}"
    return eredmeny
