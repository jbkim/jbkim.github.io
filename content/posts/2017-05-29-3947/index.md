---
title: "3D Printer – S3G, X3G 파일 포맷"
date: 2017-05-29T03:59:13Z
lastmod: 2017-05-29T03:59:47Z
slug: "3947"
categories: ["3D Printer"]
tags: ["3d printer", "X3G", "메이커봇", "S3G", "Maketbot"]
wp_id: 3947
orig_link: "http://openmicrolab.com/3d-printer-s3g-x3g-%ed%8c%8c%ec%9d%bc-%ed%8f%ac%eb%a9%a7/"
missing_images: 0
---

- S3G는 “Sanguino3 Gcode”의 약자로 3D 프린터를 제어하기 위한 언어
- 자세한 내용은 [이 링크](https://github.com/makerbot/s3g/blob/master/doc/s3gProtocol.md)를 참고
- Makerbot과 Sailfish 팀에서 기능을 추가해서 S3G와 구별하기 위해 X3G를 만듦
- Makerbot 프린터는 gcode를 직접받아서 출력하지 않음
- 따라서 ReplicatorG, MakerBot MakerWare, MakerBot Desktop 프로그램의 슬라이서에서 Gcode를 변환하는 기능이 있음
- OctoPrint의 경우 [다음 링크](https://github.com/markwal/OctoPrint-GPX/blob/master/README.md) 참고

참고: [http://www.sailfishfirmware.com/doc/details-s3g-and-x3g.html#x52-1340009.3](http://www.sailfishfirmware.com/doc/details-s3g-and-x3g.html#x52-1340009.3)
