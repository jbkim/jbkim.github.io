---
title: "S3G protocol"
date: 2017-01-04T06:20:13Z
lastmod: 2017-01-04T06:20:13Z
slug: "3848"
categories: ["3D Printer"]
tags: ["3d printer", "Makerbot", "S3G protocol", "X3G"]
wp_id: 3848
orig_link: "http://openmicrolab.com/s3g-protocol/"
missing_images: 0
---

- S3G는 “Sanguino3 Gcode”의 줄임말로 3D 프린터를 제어하는 언어임.
- 파일의 경우 .s3g를 사용하는데 MakerBot에서 이것을 차용하여 .x3g로 사용함.
- 초기에 8비트 AVR의 성능때문에 사용함.
- MakerBot의 경우 s3g, x3g파일을 처리할 수 있고, gcode를 이것으로 변환하는 translator를 내장하고 있음.
- OctoPrint의 경우 [GPX라는 플러그](http://plugins.octoprint.org/plugins/gpx/)인이 있고, [GpxUI](https://markwal.github.io/GpxUi/)라는 GUI wrapper도 있다.
- 관련 소스는 [https://github.com/markwal/GPX](https://github.com/markwal/GPX)

<strong>S3G protocol</strong>

- 관련 문서 [https://github.com/makerbot/s3g/blob/master/doc/s3gProtocol.md](https://github.com/makerbot/s3g/blob/master/doc/s3gProtocol.md)
- S3G 파이선 라이브러리 [https://github.com/makerbot/s3g](https://github.com/makerbot/s3g)

<strong>구성 및 통신</strong>

![](https://raw.githubusercontent.com/makerbot/s3g/master/doc/SystemArchitecture.png)

2가지 네트워크로 구성이 된다.

- Host network: PC와 보드로 기본적으로 시리얼이다. 115200 or 38400 bps
- Tool network: 보드와 툴사이로 RS485 사용

에러 방지를 위해 매 패킷의 마지막에 CRC를 사용

![](https://raw.githubusercontent.com/makerbot/s3g/master/doc/HostToolCommandSuccess.png)
