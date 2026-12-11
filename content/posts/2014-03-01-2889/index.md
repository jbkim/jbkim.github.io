---
title: "Arduino Ethernet 라이브러리 업데이트"
date: 2014-03-01T09:26:21Z
lastmod: 2014-03-01T09:26:21Z
slug: "2889"
categories: ["Open Source Hardware", "Development", "Network", "Wiznet"]
tags: ["Ethernet", "Arduino", "W5100", "W5200", "W5500"]
wp_id: 2889
orig_link: "http://openmicrolab.com/arduino-ethernet-%eb%9d%bc%ec%9d%b4%eb%b8%8c%eb%9f%ac%eb%a6%ac-%ec%97%85%eb%8d%b0%ec%9d%b4%ed%8a%b8/"
missing_images: 3
---

WZnet 칩 W5100, W5200과 W5500을 지원하는 통합 아두이노 라이브러리인 [Arduino Ethernet 라이브러리](https://github.com/Wiznet/WIZ_Ethernet_Library)를 업데이트 했다. 기존 코드에서 달라진 점은 다음과 같다.

- Arduino IDE 1.5.x 지원 : Arduino Due를 지원하기 위함.
- Due용 SPI 드라이버 추가
- W5200및 W5500의 경우 SPI드라이버 속도를 높였다. 무려 42Mhz까지 지원
- w5100::read\_data함수의 파라미터의 형 변경
- flush() 함수 추가

Arduino IDE 1.5.xx를 지원하기 위해서는

- 32비트 SAM용 SPI 드라이버가 추가 되야한다.
- IDE 1.5.x의 폴더 구조가 바뀌어서 헤더파일 include가 변경된다.아래 그림 참고… 예를 들면 #include “w5100.h”가 #include “utility/ w5100.h” 이런 식으로…

<em>(원본 이미지 유실)</em>

- AVR코드와의 구별은 #if defined (ARDUINO\_ARCH\_AVR)로 한다.

### W5500 SPI

<em>(원본 이미지 유실)</em>

데이터 시트에는 이론상 80Mhz까지 가능하다고 나오지만 실제로는 33Mhz 정도가 최대 SPI clock으로 명기해 놓고 있다. 그리고 Atmel SAM에서 SPI clock은 다음과 같이 결정된다. 즉 메인 클럭을 분주해서 사용을 하는데, 아두이노에서는 84Mhz를 메인으로 사용하므로 14Mhz, 28Mhz, 42Mhz, 84Mhz가 설정이 가능하다.

<em>(원본 이미지 유실)</em>

아두이노 코드에서는 다음과 같이 클럭을 분주해서 42Mhz가 가능하다. 1로 분주하면 84Mhz 인데, 칩에서는 80Mhz까지만 지원하므로 84Mhz는 지원이 안된다. 42에서 84는 갭이 크다…

<script src="https://gist.github.com/9287441.js"></script>

참고로 아두이노에서 W5100의 SPI는 4Mhz로 설정이 되어 있으니, 거의 10배 이상이 빨라짐~~
