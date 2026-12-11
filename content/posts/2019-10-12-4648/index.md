---
title: "ATTiny85 아두이노"
date: 2019-10-12T12:05:08Z
lastmod: 2019-10-12T12:05:08Z
slug: "4648"
categories: ["Arduino Tutorial", "Tip"]
tags: ["Arduino", "ATTiny"]
wp_id: 4648
orig_link: "http://openmicrolab.com/attiny85-%ec%95%84%eb%91%90%ec%9d%b4%eb%85%b8/"
missing_images: 0
---

ATTiny85는 8핀짜리 칩이나 아두이노 환경에서 개발가능하다.

- Digispark-Compatible ATtiny85 USB 같이 부트로더가 있는 보드를 사용하거나
- ATMEL ICE 같은 장비를 사용하고 아두이노 IDE에서 다운로드가 가능하다.

### Digispark-Compatible ATtiny85 USB

![](Digispark-Compatible-ATtiny85-USB_opp5wt.jpg)

![](Circuit-Diagram-of-the-ATtiny85-USB-Mini-Development-Board_ijr4av.png)

### 주의할 점

Fuse 비트를 수정하면 Reset 핀도 사용이 가능하지만 일반적으로 안쓰는 것이 좋다. 나머지 사용이 가능한 핀은 다음과 같고, 시리얼 출력은 Software Serial이 사용이 가능하다. 단 프로그래밍을 할때 8Mhz로 해야 한다. <strong>Tools</strong> –\> <strong>Board</strong> –\> <strong>ATtiny85 (internal 8 MHz clock)</strong>

[![ATmega85 Pin Reference](https://cdn.sparkfun.com/r/300-300/assets/learn_tutorials/2/7/2/ATTinyPins.png)](https://cdn.sparkfun.com/assets/learn_tutorials/2/7/2/ATTinyPins.png)

<strong>사용이 가능한 함수들</strong>:

- [pinMode()](http://arduino.cc/en/Reference/PinMode)
- [digitalWrite()](http://arduino.cc/en/Reference/digitalWrite)
- [digitalRead()](http://arduino.cc/en/Reference/digitalRead)
- [analogRead()](http://arduino.cc/en/Reference/analogRead)
- [analogWrite()](http://arduino.cc/en/Reference/analogWrite)
- [shiftOut()](http://arduino.cc/en/Reference/shiftOut)
- [pulseIn()](http://arduino.cc/en/Reference/pulseIn)
- [millis()](http://arduino.cc/en/Reference/millis)
- [micros()](http://arduino.cc/en/Reference/micros)
- [delay()](http://arduino.cc/en/Reference/delay)
- [delayMicroseconds()](http://arduino.cc/en/Reference/delayMicroseconds)
- [SoftwareSerial](http://arduino.cc/en/Reference/softwareSerial)

## Getting Extra Pins on ATtiny

핀수가 적어서 이를 유용하게 사용하기 위한 팁 – [http://www.technoblogy.com/show?LSE](http://www.technoblogy.com/show?LSE)

### 참고

- [Learn To Use ATtiny85 USB Mini Development Board](https://www.electroschematics.com/learn-to-use-attiny85-usb-mini-development-board/)
- [Re-Programming the LilyTiny / LilyTwinkle](https://learn.sparkfun.com/tutorials/re-programming-the-lilytiny--lilytwinkle?_ga=2.264132876.1850043279.1569944098-1718857984.1548206777)
- [https://m.blog.naver.com/ann\_arbor/221354732723](https://m.blog.naver.com/ann_arbor/221354732723)
