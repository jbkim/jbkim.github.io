---
title: "아두이노에서 정의되지 않은 핀 사용하기"
date: 2014-09-08T14:14:16Z
lastmod: 2016-04-19T08:58:43Z
slug: "3152"
categories: ["Arduino", "Open Source Hardware"]
tags: ["아두이노", "pinMode", "아두이노 라이브러리"]
wp_id: 3152
orig_link: "http://openmicrolab.com/%ec%95%84%eb%91%90%ec%9d%b4%eb%85%b8%ec%97%90%ec%84%9c-%ec%a0%95%ec%9d%98%eb%90%98%ec%a7%80-%ec%95%8a%ec%9d%80-%ed%95%80-%ec%82%ac%ec%9a%a9%ed%95%98%ea%b8%b0/"
missing_images: 0
---

아두이노 보드는 각종 라이브러리들을 잘 만들어 놓아 쉽게 프로그래밍이 가능하다. 일례로 가장 간단한 예제인 blink 예제를 보면 [pinMode()](http://arduino.cc/en/Reference/pinMode) 함수를 사용해서 온오프할 핀을 출력으로 정하고 [digitalWrite()](http://arduino.cc/en/Reference/digitalWrite)함수를 사용해서 LED를 온오프한다.

<em>\* 참고로 pinMode() 함수를 사용할때 주의할 점은 인자로 받아들이는 pin의 숫자가 아두이노 보드에 명기된 숫자이지 AVR칩의 pin number가 아니라는 점이다.</em>
[![](Arduino_-_PinMapping2560.png)](http://arduino.cc/en/Reference/pinMode)

Arduino Uno보드의 경우는 Atmega328칩의 모든 핀들이 보드에 나와있어서 문제가 없으나 위 그림과 같이 Arduino Mega보드의 경우 일부 핀들이 보드에 나와있지 않다. 보드에 핀이 나와있지 않으니 라이브러리에도 핀들이 정의되어 있지 않다. 따라서 만약에 이 핀들을 사용을 하려려면 라이브러리를 수정을 해야 하며, [pinMode()](http://arduino.cc/en/Reference/pinMode) 라는 함수가 어떻게 동작하는 지 알아야 한다.

<script src="https://gist.github.com/0fb1683644e0e0481d0a.js"></script>

위 코드에서 보듯이 digitalPinToBitMask() 함수와 digitalPinToPort() 함수를 어떤 포트의 어떤 핀을 설정할 것인지를 알아낸다. 이 함수들을 따라가다 보면 pins\_arduino.c pins\_arduino.h에 각 핀들이 어떤 포트에 있는지 정해져 있는데, 이곳에서 추가를 해야 한다. ATmega 2560이 아두이노에서는 디지털 핀의 경우 53번까지 정의가 되어 있으므로([ATmega2560-Arduino Pin Mapping 참고](http://arduino.cc/en/Hacking/PinMapping2560)) 정의 되어 있지 않은 핀은 이 번호뒤에 정의해서 사용하면 된다.

pins\_arduino.h 파일은 아두이노 1.0.6의 경우 아래 경로에 있다. Arduino.app/Contents/Resources/Java/hardware/arduino/variants/mega/pins\_arduino.h

<script src="https://gist.github.com/8fd56fc2e65b1e2e03b0.js"></script>
