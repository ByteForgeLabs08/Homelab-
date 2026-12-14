#!/usr/bin/env python3

import shutil
import datetime

platte = shutil.disk_usage("/")
zeitpunkt = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

belegt_gb = round(platte.used / 1024 **3, 2)
gesamt_gb = round(platte.total /1024 **3, 2)
frei_gb = round(platte.free / 1024**3, 2)
prozent = round(platte.used / platte.total *100, 2)

print(zeitpunkt, "| Festplatte/:", belegt_gb, "GB von", gesamt_gb, "GB belegt (", prozent, "%)")
print(zeitpunkt, "| Frei:", frei_gb, "GB" )

if  prozent < 70:
    print(zeitpunkt, "| Status:Grün")
elif prozent < 90:
    print(zeitpunkt, "| Status:Gelb")
else:
    print(zeitpunkt, "| Status:Rot")


