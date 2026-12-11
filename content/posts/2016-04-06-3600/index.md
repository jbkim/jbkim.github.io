---
title: "아두이노에서 ESP8266 사용하기"
date: 2016-04-06T09:29:24Z
lastmod: 2018-10-24T09:45:51Z
slug: "3600"
categories: ["IoT", "Wireless", "Wi-Fi", "Arduino", "ESP8266", "Open Source Hardware"]
tags: ["WIFI", "아두이노", "ESP8266"]
wp_id: 3600
orig_link: "http://openmicrolab.com/%ec%95%84%eb%91%90%ec%9d%b4%eb%85%b8%ec%97%90%ec%84%9c-esp8266-%ec%82%ac%ec%9a%a9%ed%95%98%ea%b8%b0/"
missing_images: 1
---

### 아두이노에서 ESP8266 사용하기

- 아두이노 IDE는 1.6.4 이상의 버전을 설치
- 아두이노의 환경설정에서 추가적인 보드매니저 URLs에 다음과 같이 입력

> http://arduino.esp8266.com/stable/package\_esp8266com\_index.json

- 툴 \> 보드매니저에서 ESP8266을 검색후 ESP8266 보드를 설치한다.

<em>(원본 이미지 유실)</em>

- 설치후 툴 \> 보드 메뉴에서 가지고 있는 ESP8266보드를 선택한다.

#### <em>(다른 사이트 이미지라 옮기지 않음: <a href="http://seeedstudio.com/depot/bmz_cache/1/15779b54e3a81b48686fc7fd13e8782d.image.200x150.jpg">원래 주소</a>)</em>

- 이 보드의 관련 정보: [https://github.com/nodemcu](https://github.com/nodemcu)
- ESP8266 보드들의 비교: [http://frightanic.com/iot/comparison-of-esp8266-nodemcu-development-boards/](http://frightanic.com/iot/comparison-of-esp8266-nodemcu-development-boards/)

#### 핀레이아웃

![](http://cdn.frightanic.com/blog/wp-content/uploads/2015/09/esp8266-nodemcu-dev-kit-v2-pins.png)

#### 간단한 Blink Test

<script src="https://gist.github.com/jbkim/8a6d064828e995dd867dad79ebb12173.js"></script>
