---
title: "Gmail의 메일을 확인해 주는 파이썬 스크립트"
date: 2012-09-01T13:41:39Z
lastmod: 2013-06-07T14:06:10Z
slug: "2311"
categories: ["Development", "Network"]
tags: ["Gmail", "Arduino", "Feedpaeser", "launchd", "Pyserial", "Python"]
wp_id: 2311
orig_link: "http://openmicrolab.com/gmail%ec%9d%98-%eb%a9%94%ec%9d%bc%ec%9d%84-%ed%99%95%ec%9d%b8%ed%95%b4-%ec%a3%bc%eb%8a%94-%ed%8c%8c%ec%9d%b4%ec%8d%ac-%ec%8a%a4%ed%81%ac%eb%a6%bd%ed%8a%b8/"
missing_images: 0
---

Gmail 계정에 새로운 메일이 있는지 확인해 주는 파이썬 스크립트이다.

Feedpaeser라이브러리가 필요하다. [http://code.google.com/p/feedparser/](http://code.google.com/p/feedparser/)

파이썬에서 시리얼을 쓰러면 Pyserial도 필요하다. [http://pyserial.sourceforge.net/](http://pyserial.sourceforge.net/)

```
import serial, sys, feedparser

#Settings - Change these to match your account details
USERNAME="username@gmail.com"
PASSWORD="yourpassword"
PROTO="https://"
SERVER="mail.google.com"
PATH="/gmail/feed/atom"

SERIALPORT = "/dev/tty.usbserial-FTDK0P3M" # Change this to your serial port!

# Set up serial port
try:
    ser = serial.Serial(SERIALPORT, 9600)
except serial.SerialException:
    sys.exit()

newmails = int(feedparser.parse(
    PROTO + USERNAME + ":" + PASSWORD + "@" + SERVER + PATH
)["feed"]["fullcount"])

# Output data to serial port
if newmails > 0: ser.write('M')
else: ser.write('N')

# Close serial port
ser.close()
```

이 코드를 일정한 시간 간격 주기적으로 실행을 하려면, Mac OS X에서는 Launchd가 필요.

Launchd관련 정보 http://zcode.sunji.net/groups/zcode/wiki/4c5b5/launchd\_\_lingon.html

Arduino + Ethernet shield로도 가능할 듯..
