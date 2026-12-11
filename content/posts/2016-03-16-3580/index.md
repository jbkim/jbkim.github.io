---
title: "Make파일을 사용해서 아두이노 스케치 다운로드"
date: 2016-03-16T02:31:53Z
lastmod: 2016-03-16T02:31:53Z
slug: "3580"
categories: ["Arduino Tutorial", "Arduino", "Open Source Hardware"]
tags: ["Arduino", "아두이노", "Make파일"]
wp_id: 3580
orig_link: "http://openmicrolab.com/make%ed%8c%8c%ec%9d%bc%ec%9d%84-%ec%82%ac%ec%9a%a9%ed%95%b4%ec%84%9c-%ec%95%84%eb%91%90%ec%9d%b4%eb%85%b8-%ec%8a%a4%ec%bc%80%ec%b9%98%eb%a5%bc-%eb%8b%a4%ec%9a%b4%eb%a1%9c%eb%93%9c/"
missing_images: 0
---

아두이노 IDE를 사용하여 스케치를 다운로드를 하면 매번 컴파일을 해서 시간이 걸린다. 따라서 Make파일을 써서 스케치를 다운로드하고 있었는데, UART to USB칩이 Atmega16U2, FTDI에서는 이상이 없었는데, Silab CP2102를 사용하면 다운로드가 안된다. 원인을 찾아보니 Make파일에서 다음과 같이 AVRDUDE\_PROGRAMMER를 stk500대신 wiring으로 하니 다운로드가 잘된다.

> #AVRDUDE\_PROGRAMMER ?= stk500
> AVRDUDE\_PROGRAMMER ?= wiring

[CP2102 드라이버](https://www.silabs.com/products/mcu/Pages/USBtoUARTBridgeVCPDrivers.aspx), [CP2102데이터시트](https://www.silabs.com/Support%20Documents/TechnicalDocs/CP2102-9.pdf)
