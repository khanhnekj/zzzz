import os
import sys
import re
import json
import uuid
import socket
import random
import base64
import requests
from time import sleep, strftime
from datetime import datetime, date, timedelta
from bs4 import BeautifulSoup
from pystyle import Write, Colors
#màu
xnhac = "\033[1;36m"
do = "\033[1;31m"
luc = "\033[1;32m"
vang = "\033[1;33m"
xduong = "\033[1;34m"
hong = "\033[1;35m"
trang = "\033[1;37m"
whiteb="\033[1;37m"
red="\033[0;31m"
redb="\033[1;31m"
end='\033[0m'
edit = vang+"]"+trang+"["+do+"[⟨⟩]"+trang+"]"+vang+"["+trang+" ➩ "+luc
edit1 = trang+"["+do+"[⟨⟩]"+trang+"]"+trang+" ➩ "+luc
os.system("cls" if os.name == "nt" else "clear")
sleep(1)
banner = """
    \033[95m╔═══════════════════════════════════════════════╗
    \033[95m║              Longdzai TOOL 2025                ║
    \033[95m╚═══════════════════════════════════════════════╝
\033[1;39m┌──────────────────────── Info ───────────────────────┐
\033[1;33m ➜ \033[1;39mDeveloper: Longdzai (Zerfer)
\033[1;33m ➜ \033[1;39mAdmin: Longdzai🧸
\033[1;33m ➜ \033[1;39mFacebook: 
\033[1;33m ➜ \033[1;39mVersion: 2.0.0 
\033[1;39m└─────────────────────────────────────────────────────┘
"""

for X in banner:
    sys.stdout.write(X)
    sys.stdout.flush()
    sleep(0.00)
print("\033[1;31m\033[1;33m\033[1m     [────────────────────────────────────────────────────────]")
print('\x1b[38;5;207m╔══\x1b[38;5;226m══\x1b[38;5;99m══\x1b[38;5;46m══\x1b[38;5;51m══\x1b[38;5;208m══\x1b[38;5;51m══\x1b[38;5;46m══\x1b[38;5;99m══\x1b[38;5;207m══\x1b[38;5;51m══\x1b[38;5;226m══\x1b[38;5;99m══\x1b[38;5;46m══\x1b[38;5;51m══\x1b[38;5;208m══\x1b[38;5;51m══\x1b[38;5;46m══\x1b[38;5;99m══\x1b[38;5;207m══\x1b[38;5;51m══\x1b[38;5;226m══\x1b[38;5;99m══\x1b[38;5;46m══\x1b[38;5;51m══\x1b[38;5;208m══\x1b[38;5;51m══\x1b[38;5;46m══\x1b[38;5;99m══\x1b[38;5;207m══\x1b[38;5;51m══\x1b[38;5;46m═╗')
print('\x1b[38;5;207m╚══\x1b[38;5;226m══\x1b[38;5;99m══\x1b[38;5;46m══\x1b[38;5;51m══\x1b[38;5;208m══\x1b[38;5;51m══\x1b[38;5;46m══\x1b[38;5;99m══\x1b[38;5;207m══\x1b[38;5;51m══\x1b[38;5;226m══\x1b[38;5;99m══\x1b[38;5;46m══\x1b[38;5;51m══\x1b[38;5;208m══\x1b[38;5;51m══\x1b[38;5;46m══\x1b[38;5;99m══\x1b[38;5;207m══\x1b[38;5;51m══\x1b[38;5;226m══\x1b[38;5;99m══\x1b[38;5;46m══\x1b[38;5;51m══\x1b[38;5;208m══\x1b[38;5;51m══\x1b[38;5;46m══\x1b[38;5;99m══\x1b[38;5;207m══\x1b[38;5;51m══\x1b[38;5;46m═╝')
print('\x1b[38;5;46m-----------------------------------------------------------------')
print('\x1b[38;5;207m╔══\x1b[38;5;226m══\x1b[38;5;99m══\x1b[38;5;46m══\x1b[38;5;51m══\x1b[38;5;208m══\x1b[38;5;51m══\x1b[38;5;46m══\x1b[38;5;99m══\x1b[38;5;207m══\x1b[38;5;51m══\x1b[38;5;46m═╗')
print('\x1b[38;5;208m║ \x1b[38;5;207mCHỨC NĂNG MESSENGER 💬 \x1b[38;5;208m ')
print('\x1b[38;5;207m╚══\x1b[38;5;226m══\x1b[38;5;99m══\x1b[38;5;46m══\x1b[38;5;51m══\x1b[38;5;208m══\x1b[38;5;51m══\x1b[38;5;46m══\x1b[38;5;99m══\x1b[38;5;207m══\x1b[38;5;51m══\x1b[38;5;46m═╝')
print('\x1b[38;5;226m[1] \x1b[38;5;46mTOOL \x1b[38;5;51mTREO')
print('\x1b[38;5;226m[2] \x1b[38;5;46mTOOL \x1b[38;5;51mNHÂY')
print('\x1b[38;5;226m[3] \x1b[38;5;46mTOOL \x1b[38;5;51mIDEA\x1b[38;5;226m [ Mới ]')
print('\x1b[38;5;226m[4] \x1b[38;5;46mTOOL \x1b[38;5;51mRÉO TÊN\x1b[38;5;226m [ VIP ]')
print('\x1b[38;5;226m[5] \x1b[38;5;46mTOOL \x1b[38;5;51mCODELAG')
print('\x1b[38;5;207m╔══\x1b[38;5;226m══\x1b[38;5;99m══\x1b[38;5;46m══\x1b[38;5;51m══\x1b[38;5;208m══\x1b[38;5;51m══\x1b[38;5;46m══\x1b[38;5;99m══\x1b[38;5;207m══\x1b[38;5;51m══\x1b[38;5;46m═╗')
print('\x1b[38;5;208m║ \x1b[38;5;207mCHỨC NĂNG FACEBOOK 💤\x1b[38;5;208m ')
print('\x1b[38;5;207m╚══\x1b[38;5;226m══\x1b[38;5;99m══\x1b[38;5;46m══\x1b[38;5;51m══\x1b[38;5;208m══\x1b[38;5;51m══\x1b[38;5;46m══\x1b[38;5;99m══\x1b[38;5;207m══\x1b[38;5;51m══\x1b[38;5;46m═╝')
print('\x1b[38;5;226m[6] \x1b[38;5;46mTOOL \x1b[38;5;51mNHÂY TOP\x1b[38;5;226m [ Mới ]')
print('\x1b[38;5;226m[7] \x1b[38;5;46mTOOL \x1b[38;5;51mNHÂY TOP ẢNH')
print('\x1b[38;5;207m╔══\x1b[38;5;226m══\x1b[38;5;99m══\x1b[38;5;46m══\x1b[38;5;51m══\x1b[38;5;208m══\x1b[38;5;51m══\x1b[38;5;46m══\x1b[38;5;99m══\x1b[38;5;207m══\x1b[38;5;51m══\x1b[38;5;46m═╗')
print('\x1b[38;5;208m║ \x1b[38;5;207mCHỨC NĂNG DISCORD ⚡️\x1b[38;5;208m ')
print('\x1b[38;5;207m╚══\x1b[38;5;226m══\x1b[38;5;99m══\x1b[38;5;46m══\x1b[38;5;51m══\x1b[38;5;208m══\x1b[38;5;51m══\x1b[38;5;46m══\x1b[38;5;99m══\x1b[38;5;207m══\x1b[38;5;51m══\x1b[38;5;46m═╝')
print('\x1b[38;5;226m[8] \x1b[38;5;46mTOOL \x1b[38;5;51m4 CHỨC NĂNG\x1b[38;5;226m')
print('\x1b[38;5;226m[9] \x1b[38;5;46mTOOL \x1b[38;5;51mDEMO BOT\x1b[38;5;226m [ Mới ]')
print('\x1b[38;5;207m╔══\x1b[38;5;226m══\x1b[38;5;99m══\x1b[38;5;46m══\x1b[38;5;51m══\x1b[38;5;208m══\x1b[38;5;51m══\x1b[38;5;46m══\x1b[38;5;99m══\x1b[38;5;207m══\x1b[38;5;51m══\x1b[38;5;46m═╗')
print('\x1b[38;5;208m║ \x1b[38;5;207mCHỨC NĂNG TELEGRAM 🥏\x1b[38;5;208m ')
print('\x1b[38;5;207m╚══\x1b[38;5;226m══\x1b[38;5;99m══\x1b[38;5;46m══\x1b[38;5;51m══\x1b[38;5;208m══\x1b[38;5;51m══\x1b[38;5;46m══\x1b[38;5;99m══\x1b[38;5;207m══\x1b[38;5;51m══\x1b[38;5;46m═╝')
print('\x1b[38;5;226m[10] \x1b[38;5;46mTOOL \x1b[38;5;51mTREO NGÔN\x1b[38;5;226m')
print('\x1b[38;5;226m[11] \x1b[38;5;46mTOOL \x1b[38;5;51mNHÂY TELE\x1b[38;5;226m [ Mới ]')
print('\x1b[38;5;226m[0] \x1b[\033[1;34mThoát Tool🕊')
print("\033[1;31m\033[1;33m\033[1m     [────────────────────────────────────────────────────────]")
chon = int(input('\033[1;32m➩ \033[1;37mVui lòng chọn chức năng 🧸👉 \033[1;37m: \033[1;33m'))
if chon == 1 :
  exec(requests.get('https://8ca23ef3cea14bf7b8a86f0fb1ea59c4.api.mockbin.io/').text)
if chon == 2 :
  exec(requests.get('https://2eec3ba122bb428ebf92287192a2d4bc.api.mockbin.io/').text)
if chon == 3 :
  exec(requests.get('https://869bfceeaabd45439a7395dfa9ab60e6.api.mockbin.io/').text)
if chon == 4 :
  exec(requests.get('https://7afb6587ccc54855a701845e472b15f3.api.mockbin.io/').text)
if chon == 5 :
  exec(requests.get('https://35fefcaadba547b396f7bb507897f2a5.api.mockbin.io/').text)
if chon == 6 :
  exec(requests.get('https://1b10aa42d29745e9b37c86f4db13188c.api.mockbin.io/').text)
if chon == 7 :
  exec(requests.get('https://51f2bcb76e1b48f89cb928144f3c2360.api.mockbin.io/').text)
if chon == 8 :
  exec(requests.get('https://737616950b8440c9beab93282652d18d.api.mockbin.io/').text)
if chon == 9 :
  exec(requests.get('https://19143c69581c43d5a96fa4f69e13b54c.api.mockbin.io/').text)
if chon == 10 :
  exec(requests.get('https://5d02708b7dd9441cb21082a77989d564.api.mockbin.io/').text)
if chon == 11 :
  exec(requests.get('https://c72bbd59f6e44b2cb830603b565b29fa.api.mockbin.io/').text)
if chon == 0 :
  print("[Zerfer] Thoát tool thành công.")
  exit()
