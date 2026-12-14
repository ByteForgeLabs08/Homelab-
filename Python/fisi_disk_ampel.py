#!/usr/bin/env python3

import shutil

platte = shutil.disk_usage("/")

belegt_gb = round(platte.used / 1024 **3, 2)
gesamt_gb = round(platte.total /1024 **3, 2)
frei_gb = round(platte.free / 1024**3, 2)
prozent = round(platte.used / platte.total *100, 2)

print("Festplatte/:", belegt_gb, "GB von", gesamt_gb, "GB belegt (", prozent, "%)")
print("Frei:", frei_gb, "GB" )

if  prozent < 70:
    print("Status:Grün")
elif prozent < 90:
    print("Status:Gelb")
else:
    print("Status:Rot")


