import socket

host = 'kafka-d44d5dc-mangrolekaju-90fb.a.aivencloud.com'
port = 26664

print('host:', host)

try:
    addrs = socket.getaddrinfo(host, port, proto=socket.IPPROTO_TCP)
    print('resolved:', addrs[0][4])
except Exception as e:
    print('resolve error:', repr(e))

try:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(5)
    s.connect((host, port))
    print('tcp connect OK')
    s.close()
except Exception as e:
    print('tcp connect failed:', repr(e))
