---
title: "ESP32 개발 환경 설정 – Mac OS"
date: 2018-07-06T06:02:04Z
lastmod: 2021-02-03T02:22:55Z
slug: "4326"
categories: ["IoT", "Wireless", "Wi-Fi", "Bluetooth"]
tags: ["bluetooth", "WIFI", "IOT", "ESP8266", "ESP32"]
wp_id: 4326
orig_link: "http://openmicrolab.com/esp32-%ea%b0%9c%eb%b0%9c-%ed%99%98%ea%b2%bd-%ec%84%a4%ec%a0%95-mac-os/"
missing_images: 0
---

Mac OS에서 ESP32 개발 환경 설정은 다음의 [링크](http://esp-idf.readthedocs.io/en/latest/get-started/index.html#introduction)를 참고한다.

![](http://esp-idf.readthedocs.io/en/latest/_images/what-you-need.png)

### Tool chain 설정

pip와 pyserial을 설치- 이 과정중에 dependency가 있는 라이브러리 설치는 sudo easy\_install xxx 형태로 설치한다.

```
sudo easy_install pip
```

```
brew install cmake ninja dfu-util
```

다음은 툴체인을 다운로드하고, 설치를 하는 과정임

```
mkdir -p ~/esp
cd ~/esp
git clone --recursive https://github.com/espressif/esp-idf.git
```

```
cd ~/esp/esp-idf
./install.sh
```

환경설정

> . $HOME/esp/esp-idf/export.sh

다음의 내용을 .bash\_profile에 추가한 다음에 esp 개발시 터미널에서 get\_idf를 실행하면 된다.

> alias get\_idf=’. $HOME/esp/esp-idf/export.sh’

추후에 리모트 깃의 내용을 업데이트 하려면 다음과 같이 한다.

```
cd ~/esp/esp-idf
git pull
git submodule update --init --recursive
```

### 프로젝트 확인

```
cd ~/esp
cp -r $IDF_PATH/examples/get-started/hello_world .
```

### 설정

```
cd ~/esp/hello_world
idf.py set-target esp32
idf.py menuconfig
```

### 빌드 및 다운로드

```
idf.py build
idf.py -p PORT flash monitor. // 빌드와 모니터링을 동시에
```

![](esp32_helloworld_jlvcal.png)

### Monitor

```
make monitor
```

To exit the monitor use shortcut <strong>Ctrl+\]</strong>
