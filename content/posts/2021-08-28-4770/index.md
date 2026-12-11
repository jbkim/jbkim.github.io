---
title: "ECG – ADS1292 module test"
date: 2021-08-28T08:24:53Z
lastmod: 2021-08-28T08:24:53Z
slug: "4770"
categories: ["Uncategorized"]
tags: ["ecg", "wio terminal", "ads1292"]
wp_id: 4770
orig_link: "http://openmicrolab.com/ecg-ads1292-module-test/"
missing_images: 0
---

심장의 ECG신호를 측정할 수 있는 ADS1292모듈을 테스트해 봤다. 먼저 Arduino Uno를 가지고 테스트를 해서 신호가 제대로 나오는 지를 확인한다.

[![](arduinoUno_ecg-300x300.jpg)](arduinoUno_ecg.jpg)

[![](ecg_uno-300x132.png)](ecg_uno.png)

신호의 출력값은 Arduino Plotter를 이용해서 확인을 한다. 다음 스텝은 이 값을

1\) SeeedStudio 의 Wio Terminal같은 디스플레이가 있는 디바이스에서 진행을 하거나,

2\) 출력값을 BLE를 이용해 웹에서 Plot을 하거나

3\) WiFi를 이용해서 서버에서 데이터를 받아서 디스플레이를 하는 3가지 형태로 진행을 할 예정~
