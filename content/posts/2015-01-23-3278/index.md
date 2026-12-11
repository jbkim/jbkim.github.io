---
title: "SparkCore 와이파이 모듈 deep update"
date: 2015-01-23T06:36:43Z
lastmod: 2015-01-23T06:38:57Z
slug: "3278"
categories: ["Wireless", "Wi-Fi", "Development"]
tags: ["WIFI", "SparkCore", "와이파이 모듈", "deep update"]
wp_id: 3278
orig_link: "http://openmicrolab.com/sparkcore-%ec%99%80%ec%9d%b4%ed%8c%8c%ec%9d%b4-%eb%aa%a8%eb%93%88-deep-update/"
missing_images: 0
---

CLI를 통해 [SparkCore](https://www.spark.io/)의 내부 펌웨어 업데이트 순서

#### 1. Spark CLI 설치

[node.js](http://nodejs.org/) 설치

> $ sudo npm install -g spark-cli
>
> $ spark cloud login

#### 2. [dfu-util 설치](/2015/01/3275/)

> brew install dfu-util

#### 3. 디바이스를 dfu mode로 진입

USB 케이블을 연결 후 Mode 버튼과 Reset 버튼을 동시에 누른후 Reset 버튼을 뗀다.

다음 커멘드를 실행한다.

> spark flash –usb deep\_update\_2014\_06

참고: [https://github.com/spark/spark-cli#performing-a-deep-update](https://github.com/spark/spark-cli#performing-a-deep-update)
