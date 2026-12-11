---
title: "ESP32에 OLED 연결하기"
date: 2018-08-01T08:04:58Z
lastmod: 2018-08-01T08:05:35Z
slug: "4359"
categories: ["IoT", "Wireless", "Wi-Fi"]
tags: ["ESP32", "OLED"]
wp_id: 4359
orig_link: "http://openmicrolab.com/esp32%ec%97%90-oled-%ec%97%b0%ea%b2%b0%ed%95%98%ea%b8%b0/"
missing_images: 0
---

SSD1306 OLED display는 다음과 같이 I2C로 연결을 한다. 참고로 ESP32 모듈의 핀맵은 [Datasheet](https://www.espressif.com/sites/default/files/documentation/esp32-wroom-32_datasheet_en.pdf)를 참고해야 한다.
![](esp32-arduino-oled-ssd1306-schematic-i2c_pd9rob.png)
그리고 ESP32 SSD1306 아두이노 라이브러리를 설치를 하고, 같이 설치되는 예제프로그램에서 하드웨어 핀에 맞게 코드를 수정하면 된다.

> // Initialize the OLED display using Wire library
> SSD1306 display(0x3c, 21, 22);

<strong>참고문서</strong>:

- [https://techtutorialsx.com/2017/12/02/esp32-arduino-interacting-with-a-ssd1306-oled-display/](https://techtutorialsx.com/2017/12/02/esp32-arduino-interacting-with-a-ssd1306-oled-display/)
- [https://dl.espressif.com/doc/esp-idf/latest/get-started/index.html](https://dl.espressif.com/doc/esp-idf/latest/get-started/index.html)
