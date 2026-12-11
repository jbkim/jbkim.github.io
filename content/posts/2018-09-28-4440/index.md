---
title: "무게센서와 HX711 사용하기"
date: 2018-09-28T08:36:37Z
lastmod: 2018-09-28T08:36:37Z
slug: "4440"
categories: ["Wi-Fi", "Arduino", "ESP8266"]
tags: ["ESP8266", "ESP32", "무게센서", "HX711"]
wp_id: 4440
orig_link: "http://openmicrolab.com/%eb%ac%b4%ea%b2%8c%ec%84%bc%ec%84%9c%ec%99%80-hx711-%ec%82%ac%ec%9a%a9%ed%95%98%ea%b8%b0/"
missing_images: 0
---

### 무게센서

![](load_cell_hn0zqk.png)

일반적으로 무게센서는 스트레인게이지(Strain Gauge) 기반의 로드셀(Lode Cell)를 사용한다. 스트레인 게이지는 저항으로 이루어진 센서로서 피 측정물에 부착되어 피 측정물의 물리적인 변형률(Strain)을 [휘스톤 브릿지](https://en.wikipedia.org/wiki/Wheatstone_bridge) 방식으로 전기적인 신호로 바꾸어 측정물의 변형량을 측정하는 저항 센서이다.

![](https://cdn.sparkfun.com/assets/learn_tutorials/3/8/3/Wheatstone-Bridge-02.jpg)

- Excitation+ (E+) or VCC is red
- Excitation- (E-) or ground is black.
- Output+ (O+), Signal+ (S+)+ or Amplifier+ (A+) is white
- O-, S-, or A- is green or blue

![](hx711_cabling_e2qlud.jpg)

### HX711

- [HX711 github library](https://github.com/bogde/HX711) 라이브러리를 Arduino에 설치
- [Sparkfun HX711 example code](https://github.com/sparkfun/HX711-Load-Cell-Amplifier) 중 캘리브레이션 코드로 캘리브레이션을 한다.

### 참고

- [Sparkfun 가이드 문서](https://learn.sparkfun.com/tutorials/load-cell-amplifier-hx711-breakout-hookup-guide?_ga=2.6286835.196014269.1538042880-991341443.1528683253)
- [Google fit 연결 응용](https://www.hackster.io/daveVertu/make-a-screen-less-google-fit-connected-smart-scale-9a5934)
- [HTTP API 사용 응용](https://www.hackster.io/luciansabo/healthzuilla-scale-c359f9)
- [ESP8266 사용 Adafruit ID 연결 응용](https://www.instructables.com/id/Wi-Fi-Smart-Scale-with-ESP8266-Arduino-IDE-Adafrui/)
