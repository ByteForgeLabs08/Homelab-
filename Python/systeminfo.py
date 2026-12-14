#!/usr/bin/env python3
import getpass
import socket
import platform
import datetime

print("Benutzer:", getpass.getuser())
print("Hostname:", socket.gethostname())
print("Python-Version:", platform.python_version())
print("Datum und Uhrzeit:", datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
