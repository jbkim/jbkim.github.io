---
title: "CH340 USB to Serial driver"
date: 2017-06-16T01:39:01Z
lastmod: 2017-11-25T08:10:21Z
slug: "3956"
categories: ["Development"]
tags: ["ch340", "ch341", "usb to serial"]
wp_id: 3956
orig_link: "http://openmicrolab.com/ch340-usb-serial-driver/"
missing_images: 0
---

WCH라는 중국회사의 CH340시리즈의 맥용 USB to Serial Driver.

[http://www.wch.cn/download/CH341SER\_MAC\_ZIP.html](http://www.wch.cn/download/CH341SER_MAC_ZIP.html)

만약 설치에 문제가 발생하면, 다음과 같은 작업을 한후 다시 설치한다.

1\. 기존 드라이버 제거

`sudo rm -rf /System/Library/Extensions/usb.kext`

`sudo rm -rf /Library/Extensions/usbserial.kext`

2\. 맥을 재시작

3\. 드라이버 패키지 파일 재설치

4\. 재부팅
