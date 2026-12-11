---
title: "mbed – SeeedArch 프로그래밍하기"
date: 2014-03-06T06:42:53Z
lastmod: 2014-03-08T13:09:58Z
slug: "2899"
categories: ["ARM", "mbed"]
tags: ["Arduino", "arm", "mbed", "SeeedArch", "Automator"]
wp_id: 2899
orig_link: "http://openmicrolab.com/mbed-seeedarch-%ed%94%84%eb%a1%9c%ea%b7%b8%eb%9e%98%eb%b0%8d%ed%95%98%ea%b8%b0/"
missing_images: 3
---

### SeeedArch

[mbed](http://mbed.org/)의 플랫폼 중의 하나인 Seeedstudio에서 만든 보드, [SeeedArch](http://mbed.org/platforms/Seeeduino-Arch/)를 테스트중이다. 이 보드의 스펙은 다음과 같다.

- mbed enabled

  - online development tools
  - easy to use C/C++ SDK
  - lots of published libraries, projects
- Standard Arduino Appearance, two Grove connectors

  - available with 3.3V compatible shields
  - a large number of grove modules
- Drag-n-drop programming
- NXP LPC11U24 MCU

  - Low power ARM Cortex-M0 Core
  - 48MHz, 32KB Flash, 8KB RAM, 4KB EEPROM
  - USB Device, 2xSPI, UART, I2C

이 보드의 가장 큰 특징은 보드의 형태가 아두이노 보드와 같아서 아두이노 쉴드를 연결할 수 있다.

<em>(원본 이미지 유실)</em>

코딩은 mbed의 웹컴파일러로 하고 다운로드 역시 msd로 잡히는 외장드라이브에 copy를 하면 되는데, Mac이나 Linux에서는 Windows와 달리 drag & drop이 안된다.

### 프로그래밍 방법 (Mac)

- 보드의 왼쪽에 있는 리셋 버튼을 길게 누른다. (짧게 누르면 H/W 리셋이고, 길게 누르면 ISP 모드이다.)
- 그러면 Finder에 CRP DISABLED 라고 스토리지가 잡힌다. Windows에서는 이 폴더에 있는 firmware.bin을 지우고 새로운 firmware.bin을 copy하면 되지만 Mac에서는 Terminal에서 다음과 같이 dd 명령어로 copy한다.
- <strong>dd if=새로운 firmware 파일명 of=/Volumes/CRP\\ DISABLD/firmware.bin conv=notrunc</strong>

좀 더 쉽게하기위해서 Mac의 Automator를 사용하여 쉘 스크립트를 만든다.

- <strong>dd if=$\* of=/Volumes/CRP\\ DISABLD/firmware.bin conv=notrunc</strong>

<em>(원본 이미지 유실)</em>

### LED blink 프로그래밍

<em>(원본 이미지 유실)</em>

관련정보: [SeeedStudio WiKi](http://www.seeedstudio.com/wiki/Seeeduino_Arch)
