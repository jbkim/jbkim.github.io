---
title: "벽돌된 Arduino Pro Micro 살리기"
date: 2018-02-13T11:40:34Z
lastmod: 2018-02-13T11:40:34Z
slug: "4217"
categories: ["Arduino", "Tip"]
tags: ["Arduino", "Arduino Pro Micro"]
wp_id: 4217
orig_link: "http://openmicrolab.com/%eb%b2%bd%eb%8f%8c%eb%90%9c-arduino-pro-micro-%ec%82%b4%eb%a6%ac%ea%b8%b0/"
missing_images: 0
---

Sparkfun사의 [Arduino Pro Micro](https://www.sparkfun.com/products/12640)는 ATmega32U4를 사용하고 USB CDC기능이 있다. 문제는 이 보드를 잘못 프로그래밍하면, 즉 아두이노에서 디바이스 선택을 잘못하거나, 5V 디바이스(16Mhz)인데 3.3V 디바이스(8Mhz)로 선택을 해서 프로그래밍을 하면 USB CDC포트가 사라져서 더 이상 프로그래밍을 할 수 없다.

### 해결 방법

Serial 포트를 연결해서 전원을 공급하고 보드의 RST와 GND를 연결했다 떼면, PC에서 시리얼 포트가 잡힌다. 이때 아두이노에서 제대로 된 세팅으로 다시 프로그래밍을 하면 된다.

![](https://cdn.sparkfun.com/assets/6/d/3/4/a/523c8e23757b7fbe5f8b4584.png)
