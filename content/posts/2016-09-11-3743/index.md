---
title: "BBC micro:bit 분석"
date: 2016-09-11T14:45:36Z
lastmod: 2016-12-06T03:01:30Z
slug: "3743"
categories: ["ARM", "mbed", "Microbit", "Infomation", "Development"]
tags: ["mbed", "BBC micro:bit", "microbit"]
wp_id: 3743
orig_link: "http://openmicrolab.com/bbc-microbit-%eb%b6%84%ec%84%9d-1/"
missing_images: 0
---

BBC [micro:bit](http://microbit.co.uk/)는 영국에서 컴퓨터 교육용으로 디자인된 마이크로컨트롤러 보드이다.

![](MicroBit_board_xcvrdp.jpg)

<strong>개발에 참여한 파트너사들</strong>

- Microsoft – Block Editor, Touch Develop 개발
- [Lancaster University – Device runtime개발](https://lancaster-university.github.io/microbit-docs/)
- Farnell element14 – 디바이스 생산
- [Nordic Semiconductor – MCU 제공](https://www.nordicsemi.com/eng/Products/Bluetooth-low-energy/nRF51822)
- NXP Semiconductors – USB인터테이스 칩 및 센서 칩제공
- ARM Holdings – [mbed](https://developer.mbed.org/) 하드웨어, 컴파일러 서비스
- [Technology Will Save Us – 하드웨어 디바이스 개발](https://www.techwillsaveus.com/)
- [Samsung – 안드로이드 앱 개발](http://www.samsung.com/uk/microbit/)
- [ScienceScope](https://sciencescope.uk/) –iOS앱 개발
- Python Software Foundation – [MicroPython](https://en.wikipedia.org/wiki/MicroPython) 제공, 웹기반 파이썬 에디터 개발
- [Bluetooth SIG](https://www.bluetooth.com/) – Developed the custom Bluetooth LE profile.

<strong>하드웨어</strong>

![](rxubgeld_nw7b6q.png)

- 메인 MCU: ARM CortexM0 코어에 블루투스 LE가 내장된 노르딕사의 nRF51822 (256KB flash, 16KB SRAM)
- 인터테이스 칩: USB 2.0 OTG가 내장된 NXP의 KL26Z (CortexM0+)가 DAPLink를 제공하여, 가상 USB 플래시 드라이브를 제공해서 펌웨어 업데이트를 가능하게 하며, USB 파워를 받아서 전압 레귤레이터의 역할. 관련 포스팅
- 3축 가속도 칩: NXP MMA8652, 메인 MCU와 I2C로 연결
- 3축 지자기센서 칩: NXP MAG3110, 메인 MCU와 I2C로 연결
- 5×5 LED 어레이
- 2개의 버튼

<strong>핀아웃</strong>

![](microbit_pinout_vatsl4.png)

[<strong>소프트웨어</strong>](https://www.microbit.co.uk/create-code)

모두다 브라우저기반의 컴파일러를 제공하며, 난이도에 따라 아래 그림 처럼 3가지로 나뉠 수 있다.

![](hwbxnjaw_om9xgm.png)

- CodeKingdoms – 자바스크립트
- Microsoft Block Editor – [Blockly](https://en.wikipedia.org/wiki/Blockly)
- Microsoft [TouchDevelop](https://www.touchdevelop.com/microbit)
- MicroPython
- [mbed에서 사용하기](https://developer.mbed.org/teams/microbit/)
- [Espruino에서 사용하기](http://www.espruino.com/MicroBit)

<strong>아키텍처</strong>

![](Architecture-768x432_q9tqcf.png)

<strong>기타</strong>

- [DAPLink펌웨어 업데이트 하기](https://www.mbed.com/en/development/hardware/prototyping-production/daplink/daplink-on-kl26z/#Updating_your_DAPLink_firmware)
- [mbed microbit library](https://developer.mbed.org/platforms/Microbit/#firmware)
- [Microbit 오픈소스](https://www.microbit.co.uk/open_source#)
- [오프라인에서 Microbit 컴파일하고 다운로드하기](https://lancaster-university.github.io/microbit-docs/offline-toolchains/)

<strong>관련자료</strong>

- [Bluetooth SIG에서 제공하는 4부작 웨비나](https://www.bluetooth.com/news-events/bluetooth-events/webinars) : 주로 BT관련 내용이 많다.
- [http://bluetooth-mdw.blogspot.kr/p/bbc-microbit.html](http://bluetooth-mdw.blogspot.kr/p/bbc-microbit.html): BT개발자의 블로그
- [https://m.pxt.io/](https://m.pxt.io/)
- [http://www.samsung.com/uk/microbit/](http://www.samsung.com/uk/microbit/)
- [https://www.techwillsaveus.com/microbit/](https://www.techwillsaveus.com/microbit/)
- [https://www.kitronik.co.uk/bbc-micro-bit-accessories.html](https://www.kitronik.co.uk/bbc-micro-bit-accessories.html)
- [https://codekingdoms.com](https://codekingdoms.com)
- [http://research.microsoft.com/en-us/projects/microbit/](http://research.microsoft.com/en-us/projects/microbit/)
- [https://github.com/Microsoft/microbit-touchdevelop](https://github.com/Microsoft/microbit-touchdevelop)
