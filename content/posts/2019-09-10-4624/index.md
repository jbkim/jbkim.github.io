---
title: "태양광 충전"
date: 2019-09-10T04:03:00Z
lastmod: 2019-09-10T04:06:21Z
slug: "4624"
categories: ["Infomation", "Development"]
tags: ["태양광", "solar panel", "태양광충전"]
wp_id: 4624
orig_link: "http://openmicrolab.com/%ed%83%9c%ec%96%91%ea%b4%91-%ec%b6%a9%ec%a0%84/"
missing_images: 0
---

### 태양광 패널

태양광 패널에서 생성된 전력을 충전회로를 통해 밧데리에 충전을 한다. 일반적으로 태양광 패널은 6V, 12V이다. 관련한 솔루션을 찾아보니 한 3가지 정도가 나온다.

- [SeeedStudio 자료](http://wiki.seeedstudio.com/Solar_Charger_Shield_V2.2/) : CN3065 사용
- [Cooking-Hack 자료](https://www.cooking-hacks.com/documentation/tutorials/arduino-solar/): 듀얼 입력 처리. MAX1551 사용
- [Adafruit 자료](https://learn.adafruit.com/usb-dc-and-solar-lipoly-charger?view=all): MCP73871 사용. 태양광 충전시 Max Power Point Tracker (MPPT) 까지 설명이 되어 있어서 읽어 보면 좋음.

### Dual Power 입력의 처리

<strong>MAX1551</strong>같은 칩을 사용하거나. 다음과 같이 처리하면 첫번째 파워가 연결이 됐을 경우 2번째 파워를 통한 입력을 막을 수 있다.

A P-channel MOSFET, M1, is used to prevent back conducting into the 2nd power supply when the 1st power supply is present and Schottky diode, D1, is used to prevent 2nd power supply loss through the 1kΩ pull-down resistor.

![](DualPower_Input_a106vh.png)
