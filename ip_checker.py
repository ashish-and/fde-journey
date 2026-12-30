def check_ip(ip_addr):
    if ip_addr.count(".") != 3:
        return (f"Invalid IP address: {ip_addr}")
    ip_addr_list=ip_addr.split(".")

    for ip in ip_addr_list:
        if ip.isdigit():
            ip=int(ip)
            if ip >=0 and ip <= 255:
                continue
            else:
                return(f"Invalid IP address: {ip_addr}")
        else:
            return(f"Invalid IP address: {ip_addr}")    

    return(f"Valid IP address: {ip_addr}")

print(check_ip("0.0.0.0"))
print(check_ip("121.10.0.190"))
print(check_ip("255.255.255.255"))
print(check_ip("124.0.b.11"))
print(check_ip("10.-1.196.1000"))
