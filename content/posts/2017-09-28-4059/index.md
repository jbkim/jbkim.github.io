---
title: "중국산 FTDI 보드 개조"
date: 2017-09-28T04:56:38Z
lastmod: 2017-09-28T04:56:38Z
slug: "4059"
categories: ["Development"]
tags: ["serial to USB", "FTDI", "중국산 FTDI 보드 개조", "Silab"]
wp_id: 4059
orig_link: "http://openmicrolab.com/%ec%a4%91%ea%b5%ad%ec%82%b0-ftdi-%eb%b3%b4%eb%93%9c-%ea%b0%9c%ec%a1%b0/"
missing_images: 0
---

Silab기반의 Serial to USB보드는 문제가 있어서 FTDI 기반의 보드를 구매하려다 보니, [Sparkfun사의 보드](http://www.devicemart.co.kr/1290792)는 18,000원이나 한다. 그래서 디바이스 마트에서 구매한 4,000원 짜리 [중국산 보드](http://www.devicemart.co.kr/1326836). 뒷면에 점퍼로 3.3V로 변환이 가능하다고 해서, 당연히 TXD 시그널도 3.3V 라고 생각을 했는데, 5V 레벨이다. ㅠㅠ

그냥 USB로부터 5V 입력을 VDDIO(#4)에 같이 연결하고 3V3OUT(#17)를 출력에 연결을 해놨는데, 칩을 떼고 VDDIO에 연결된 5V패턴을 자르고 3V3OUT을 연결하면 시그널 레벨들도 3.3V가 된다.

![](ftdi_ioxxwz.png)

![](ftdi_1_jbpokm.jpg)![](ftdi_2_bajtwd.jpg)
