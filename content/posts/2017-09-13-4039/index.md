---
title: "Mac OS에서 ESP8266 개발 환경"
date: 2017-09-13T04:06:37Z
lastmod: 2018-10-24T09:45:06Z
slug: "4039"
categories: ["IoT", "Wireless", "Arduino", "ESP8266", "Open Source Hardware"]
tags: ["Arduino", "ESP8266", "ESP8266 개발 환경", "Sming"]
wp_id: 4039
orig_link: "http://openmicrolab.com/mac-os%ec%97%90%ec%84%9c-esp8266-%ea%b0%9c%eb%b0%9c-%ed%99%98%ea%b2%bd/"
missing_images: 0
---

### 아두이노

1\. Arduino \> Preferences… 의 메뉴에서 추가적인 보드매니저 URLs에 다음의 링크를 입력한다.

http://arduino.esp8266.com/stable/package\_esp8266com\_index.json

![](ESP_Arduino_qgvl3z.png)

2\. 툴 \> 보드 \> 보드 매니저… 의 메뉴의 필터에 ESP를 입력 후 esp8266을 선택후 설치한다.

![](ESP8266_Arduino_uewfwx.png)

### [Sming](https://github.com/SmingHub/Sming)

맥에서는[https://github.com/SmingHub/Sming/wiki/MacOS-Quickstart](https://github.com/SmingHub/Sming/wiki/MacOS-Quickstart) 이 링크의 내용대로 따라하면 별 무리가 없다. 즉 이클립스, 툴체인, ESP SDK를 설치하고 Sming core를 빌드한다.

이클립스의 환경설정에서 SMING\_HOME, ESP\_HOME 설정을 한다.

![](ESP_Eclipse_xkwyit.png)

SmingFramework의 Makefile-project.mk파일에서 ESPTOOL2의 경로를 다음과 같이 수정한다.

> ESPTOOL2 ?= /opt/esp-open-sdk/utils/esptool2

Makefile-macos.mk파일에서 ESPTOOL의 경로를 다음과 같이 수정하고, COM\_PORT항목도 환경에 맞게 수정한다.

> ESPTOOL ?= $(ESP\_HOME)/utils/esptool.py

Basic\_Blink 프로젝트의 Makefile-user.mk파일도 다음과 같이 수정한다.

> \# Local build configuration
>
> \## Parameters configured here will override default and ENV values.
>
> \## Uncomment and change examples:
>
> \## Add your source directories here separated by space
>
> MODULES = app
>
> EXTRA\_INCDIR = include
>
> \## ESP\_HOME sets the path where ESP tools and SDK are located.
>
> \## Windows:
>
> \# ESP\_HOME = c:/Espressif
>
> \## MacOS / Linux:
>
> ESP\_HOME = /opt/esp-open-sdk
>
> \## SMING\_HOME sets the path where Sming framework is located.
>
> \## Windows:
>
> \# SMING\_HOME = c:/tools/sming/Sming
>
> \## MacOS / Linux
>
> SMING\_HOME = /opt/sming/Sming
>
> \## COM port parameter is reqruied to flash firmware correctly.
>
> \## Windows:
>
> \# COM\_PORT = COM3
>
> \## MacOS / Linux:
>
> COM\_PORT = /dev/tty.usbserial-A50285BI
>
> \## Com port speed
>
> COM\_SPEED= 115200
>
> \## Configure flash parameters (for ESP12-E and other new boards):
>
> SPI\_MODE = dio
>
> \## SPIFFS options
>
> #DISABLE\_SPIFFS = 1
>
> SPIFF\_FILES = files

<strong>Sming 프레임워크 소스코드를 불러와서 라이브러리를 빌드</strong>

- Eclipse 실행
- \[File -\> Import -\> General -\> Existing Project into Workspace\] 선택
- \[Select root directory\] 에서 SmingFramework 프로젝트 폴더를 선택
- 프로젝트에서 Build

<strong>Blink 예제 빌드 확인</strong>

- \[File -\> Import -\> General -\> Existing Project into Workspace\] 선택
- \[Select root directory\] Basic\_Blink 프로젝트 폴더선택
- 프로젝트에서 Build

프로젝트 빌드가 성공하면 \[프로젝트 폴더\\out\\firmware\] 폴더안에 \*.bin 파일들이 생긴다.

<strong>참고</strong>

- [https://blog.attachix.com/sming-for-esp8266-programming-for-esp8266-part-3/](https://blog.attachix.com/sming-for-esp8266-programming-for-esp8266-part-3/)
- [http://www.hardcopyworld.com/gnuboard5/bbs/board.php?bo\_table=lecture\_esp&wr\_id=38](http://www.hardcopyworld.com/gnuboard5/bbs/board.php?bo_table=lecture_esp&wr_id=38)
