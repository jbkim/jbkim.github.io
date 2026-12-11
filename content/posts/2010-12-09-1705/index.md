---
title: "모니터링을 위한 무선 센서 시스템"
date: 2010-12-09T07:21:42Z
lastmod: 2013-06-07T14:06:11Z
slug: "1705"
categories: ["Development", "Network"]
tags: ["802.11n", "Redpine", "센서네트워크"]
wp_id: 1705
orig_link: "http://openmicrolab.com/%eb%aa%a8%eb%8b%88%ed%84%b0%eb%a7%81%ec%9d%84-%ec%9c%84%ed%95%9c-%eb%ac%b4%ec%84%a0-%ec%84%bc%ec%84%9c-%ec%8b%9c%ec%8a%a4%ed%85%9c/"
missing_images: 2
---

## 출처 : [Designing a Wireless Sensor System for Storage Monitoring](http://www.sensorsmag.com/networking-communications/wireless/designing-a-wireless-sensor-system-storage-monitoring-7511)

<em>(원본 이미지 유실)</em>
-. 창고 및 냉장 시스템의 온도, 습도, 문 개폐를 감지 및 모니터링
-. Redpine Signals 의 802.11n모듈을 사용
-. 온, 습도를 위한 센서는 Sensirion의 SHT75를 사용 (I2C 인터페이스)
<em>(원본 이미지 유실)</em>

cfile6.uf.111F3B224D00825E229292.pdf
-. 문개폐의 감지는 I/O를 이용
-.Zigbee나 Bluetooth에 비해 Wi-Fi 솔루션이 좋은 이유는 이미 네트워크 인프라가 깔려 있기 때문
-. 전력소모면에서 TCP 보다는 UDP 가 유리, 왜냐면 TCP의 경우 접속을 해야 하므로 ON 되는 시간이 길다.
