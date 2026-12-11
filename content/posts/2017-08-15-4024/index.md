---
title: "아두이노 적외선 통신"
date: 2017-08-15T01:02:01Z
lastmod: 2017-08-17T01:51:11Z
slug: "4024"
categories: ["Arduino Tutorial"]
tags: ["Arduino", "아두이노", "적외선 통신", "Ir"]
wp_id: 4024
orig_link: "http://openmicrolab.com/%ec%95%84%eb%91%90%ec%9d%b4%eb%85%b8-%ec%a0%81%ec%99%b8%ec%84%a0-%ed%86%b5%ec%8b%a0/"
missing_images: 0
---

<strong>IR ([Infrared](https://en.wikipedia.org/wiki/Infrared)) 통신</strong>

적외선을 이용한 통신인데, 적외선은 빛에 포함되어 있다. 따라서 이것을 통신에 이용하기위해 38Khz modulation을 한다. IR 수신할때 문제는 리모콘에만 반응하지 않고, 형광등이나 빛에 오동작 할 수 도 있다는 것.

<strong>Modulation</strong>

![](https://cdn.sparkfun.com/r/600-600/assets/9/3/2/b/a/5159e97ece395f9643000000.jpg)

<strong>Demodulation</strong>

![](https://cdn.sparkfun.com/r/600-600/assets/4/1/6/1/c/5159e980ce395f8840000000.jpg)

<strong>IR Receiver Pinout</strong>

[TSOP382 datasheet](http://www.sparkfun.com/datasheets/Sensors/Infrared/tsop382.pdf?_ga=2.139818227.1550690696.1502755614-1828696942.1487513070)

![](https://cdn.sparkfun.com/assets/6/a/f/b/f/524b36e8757b7f3d6c8b4567.png)

<strong>IR Protocol</strong>

> (IR) ProtocolAn algorithm for turning a number of parameters into an [IR signal](http://www.harctoolbox.org/Glossary.html#IrSignal). It defines the necessary parameters and their allowed values. In almost all protocols, the most frequently changing parameter is called “F” (function number). Almost all protocols have a “device number” called “D”. Many protocols have a “sub-device” number, called “S”. A few protocols have a [toggle](http://www.harctoolbox.org/Glossary.html#Toggle) parameter, in general called “T”, and being [persistent](http://www.harctoolbox.org/Glossary.html#PersistantParameter). A protocol may also have other parameters, with “arbitrary” names.

<strong>참고</strong>

- <strong>IR 아두이노 라이브러리 [IR Arduino Library](https://github.com/shirriff/Arduino-IRremote)</strong>
- IR DB site: [http://irdb.tk/](http://irdb.tk/)
- [Pronto Hex 변환라이브러리](https://github.com/probonopd/ProntoHex)
- [Espruino IR](https://www.espruino.com/Puck.js+Infrared)
- [Data Formats for IR Remote Control](https://www.vishay.com/docs/80071/dataform.pdf)
- [IR 관련 용어 정리](http://www.harctoolbox.org/Glossary.html#Glossary)
- [https://learn.sparkfun.com/tutorials/ir-communication](https://learn.sparkfun.com/tutorials/ir-communication)
- [http://www.righto.com/2009/08/multi-protocol-infrared-remote-library.html](http://www.righto.com/2009/08/multi-protocol-infrared-remote-library.html)
