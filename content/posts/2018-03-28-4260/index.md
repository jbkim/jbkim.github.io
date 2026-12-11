---
title: "AVR Studio 4에서 Atmel Studio 7에서 마이그레이션"
date: 2018-03-28T02:16:21Z
lastmod: 2018-03-28T03:08:47Z
slug: "4260"
categories: ["Open Source Hardware", "Development"]
tags: ["AVR Studio 4", "Atmel Studio 7", "Jungo", "AVRISP"]
wp_id: 4260
orig_link: "http://openmicrolab.com/avr-studio-4%ec%97%90%ec%84%9c-atmel-studio-7%ec%97%90%ec%84%9c-%eb%a7%88%ec%9d%b4%ea%b7%b8%eb%a0%88%ec%9d%b4%ec%85%98/"
missing_images: 0
---

AVR Studio 4에서는 AVRISP mkII의 윈도우즈 USB 디바이스 드라이버가 Jungo 드라이버로 장치관리자의 Jungo아래 WinDriver와 함께 설치가 된다. 하지만 Atmel Studio 7이 설치가 되면 이것이 삭제가 되면서 Atmel아래 AVRISP mkII가 생기면서 더이상 AVR Studio 4에서는 AVRISP mkII는 잡히지 않는다

![](Jungo_eccmcw.png)

문제는 Atmel Studio 7에서 오래전에 구매한 AVRISP mkII를 연결을 하니, firmware를 업데이트 하라고 나온다.

![](avrisp_fwup_cvspmw.png)

하지만 정품 툴이 아니라서 업데이트가 되지 않는다. 이것을 해결하려면 Tools \> Options \> Tool Settings \>Check Firmware의 항목을 False로 하면 진행이 된다.

![](avrISP_z8uwij.png)

참고로 만약 지워진 AVR Studio 4의 Jungo 드라이버만 다시 설치를 하려면, C:\\Program Files (x86)\\Atmel\\AVR Jungo USB\\usb64 폴더에서 관리자 계정으로 커멘드 창에서 다음과 같은 명령으로 드라이버 설치가 가능하다.

> wdreg -inf windrvr6.inf install

<strong>참고</strong>: [https://www.olimex.com/Products/AVR/Programmers/AVR-ISP-MK2/open-source-hardware](https://www.olimex.com/Products/AVR/Programmers/AVR-ISP-MK2/open-source-hardware)

AVR Studio 4 다운로드
