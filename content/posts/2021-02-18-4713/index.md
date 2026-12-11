---
title: "PlatformIO, Arduino에서의 핀매핑 정보"
date: 2021-02-18T08:23:52Z
lastmod: 2021-02-18T08:23:52Z
slug: "4713"
categories: ["Arduino", "Open Source Hardware", "Infomation", "Development"]
tags: ["Arduino", "platformIO", "아두이노핀매핑"]
wp_id: 4713
orig_link: "http://openmicrolab.com/platformio-arduino%ec%97%90%ec%84%9c%ec%9d%98-%ed%95%80%eb%a7%a4%ed%95%91-%ec%a0%95%eb%b3%b4/"
missing_images: 0
---

펌웨어 개발을 할때 MCU의 I/O핀을 맵핑해서 사용을 하게 된다. 아두이노의 경우에는 실제 HW 핀 매핑을 MCU 벤더에서 제공하는 것 처럼 low level로 access하지 않고, 보드의 실크에 적혀있는 핀 번호로 access할 수 있도록 추상화를 해 놓았다. 실제로 핀 매핑이 어떻게 되는지 보려면 맥의 경우 $HOME/라이브러리/Arduino15/packages 아래에 각 플랫폼 별로 되어 있는 폴더를 확인해 봐야 한다. 예를 들면 adafruit의 경우 /packages/adafruit/hardware/nrf52/0.21.0/variants/feather\_nrf52840\_express/variant.h파일과 variant.cpp 파일을 확인해 보면 된다.

PlatformIO도 아두이노와 마찬가지로 VSCode에 설치를 하면 맥에서는 $HOME/.platformio/packages 폴더 아래에 각각의 프레임워크에서 사용하는 bootloader, library들이 설치가 되어 있다.

[![](platformIO-1024x293.png)](platformIO.png)
