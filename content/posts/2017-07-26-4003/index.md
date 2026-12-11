---
title: "CREATOR Pro 보드 사용 및 분석"
date: 2017-07-26T07:09:23Z
lastmod: 2018-10-24T09:45:21Z
slug: "4003"
categories: ["IoT", "Wireless", "mbed", "Open Source Hardware"]
tags: ["WIFI", "Arduino", "mbed", "CREATOR Pro", "RAK473", "RTL8711", "RTL8710"]
wp_id: 4003
orig_link: "http://openmicrolab.com/creator-pro-%eb%b3%b4%eb%93%9c-%ec%82%ac%ec%9a%a9-%eb%b0%8f-%eb%b6%84%ec%84%9d/"
missing_images: 0
---

[Rak Wireless](http://www.rakwireless.com/en/)사의 CREATOR Pro 보드는 Arduino Uno의 폼펙터를 가지며, RAK473 WiFi 모듈을 사용하고 NXP사의 LPC11U35를 사용해서 mbed에서도 프로그래밍이 가능하고, Arduino에서도 프로그래밍이 가능하다. [WiKi](http://wiki.rakwireless.com/doku.php?id=wisnode_series:creator_pro)에 나온 이 제품의 정보는 다음과 같은데, Realtek사의[Ameba RTL8710보드](https://www.amebaiot.com/en/)와 거의 동일하다.

> CREATOR is a programmable platform for developing all kind of IoT applications. CREATOR is equiped with various peripheral interfaces, including Wifi, GPIO, I2C, UART, PWM, ADC. Through these interfaces, CREATOR can connect with electronic components such as LED, switches, manometer, hygrometer, PM2.5 dust sensors etc.
> The collected data can be uploaded via WiFi, and be utilized by applications on smart devices to realize IoT implementation.
> CREATOR and Arduino Uno have similar size, and the pins on CREATOR are compatible with Arduino Uno. CREATOR uses Micro USB to supply power, which is common in many smart devices.
> Currently, CREATOR currently supports Windows XP/7/8 32 and 64 bits and MAC OS operating systems. In this example, please use Arduino IDE with version 1.6.7 or later.

<em>(다른 사이트 이미지라 옮기지 않음: <a href="http://wiki.rakwireless.com/lib/exe/fetch.php">원래 주소</a>)</em>

<strong>LPC11U35의 역할</strong>

- CMSYS-DAP가 내장
- RAK473를 프로그래밍 및 디버깅이 가능하게 함
- CMSYS-DAP 펌웨어는 JTAG을 통해서 업로드하고, 이후에는 CRP-DISABLED에 파일을 Copy하면 된다. <strong>문제는 Mac에서 파일을 카피하면 안되고 윈도우즈에서만 된다.</strong> [관련자료](https://www.amebaiot.com/en/change-dap-firmware/)
- Tindie에서 $15에 판매하는 같은 기능을 갖는 [외장형 보드](https://www.tindie.com/products/microwavemont/ameba-rtl8710-programmer-for-arduino-ide/)

<strong>RAK473</strong>

- Realtek사의 [RTL8711AM](http://www.realtek.com/products/productsView.aspx?Langid=1&PNid=33&PFid=45&Level=4&Conn=3&ProdID=363)을 사용함
- AT command로 동작함
- [구체적인 정보](http://wiki.rakwireless.com/doku.php?id=iot-product:rak473)
- [유사한 제품들](https://ko.aliexpress.com/wholesale?catId=0&initiative_id=SB_20170725030857&SearchText=rtl8710)

![](http://www.cnx-software.com/wp-content/uploads/2016/08/Realtek_Ameba_Comparison_Table.png)

<strong>Rak 홈페이지의 자료 및 Github의 자료</strong>

- [Software Development](http://www.rakwireless.com/en/download/Wis%20Creator%20Pro/Software%20Development)
- [Hardware Schematics](http://www.rakwireless.com/en/download/Wis%20Creator%20Pro/Hardware%20Design)
- [Tool](http://www.rakwireless.com/en/download/Wis%20Creator%20Pro/Tools)
- [CREATOR-Arduino-SDK](https://github.com/RAKWireless/CREATOR-Arduino-SDK)
- [CREATOR-Standard-SDK](https://github.com/RAKWireless/CREATOR-Standard-SDK)

<strong>아두이노 개발 환경에서 사용법</strong>

- [CREATOR pro :\[RAK47X-RTL8711\] Development environment](http://docs.rakwireless.com/en/Wis%20Creator%20Pro/Software%20Development/CREATOR%20pro%20Development%20environment%20.pdf)
- [이 자료를 한글로 번역한 자료](https://github.com/jbkim/CreatorPro/blob/master/CREATOR%20Development%20Environment%20for%20MAC_KOR.pdf)

<strong>추가적으로 함께 보면 좋은 자료</strong>

- [https://www.rtl8710forum.com/viewtopic.php?f=3&t=5](https://www.rtl8710forum.com/viewtopic.php?f=3&t=5)
- [http://www.cnx-software.com/2016/08/01/development-resources-for-realtek-ameba-rtl8710-rtl8711-and-rtl8195-wifi-socs/](http://www.cnx-software.com/2016/08/01/development-resources-for-realtek-ameba-rtl8710-rtl8711-and-rtl8195-wifi-socs/)
