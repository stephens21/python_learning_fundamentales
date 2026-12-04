import device_info as device

router_1 =  device.Device(name="Router-01", ip_address="192.168.1.1", brand="Cisco")
print(router_1.display_device())

