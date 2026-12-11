---
title: "아두이노의 신제품"
date: 2011-09-22T08:04:07Z
lastmod: 2011-09-22T08:04:07Z
slug: "2092"
categories: ["Open Source Hardware"]
tags: ["Arduino", "아두이노", "Arduino Due", "Arduino Leonardo", "H&amp;D wireless", "WiFi shield"]
wp_id: 2092
orig_link: "http://openmicrolab.com/%ec%95%84%eb%91%90%ec%9d%b4%eb%85%b8%ec%9d%98-%ec%8b%a0%ec%a0%9c%ed%92%88/"
missing_images: 1
---

<em>(원본 이미지 유실)</em>

For the second year in a row we decided to announce our new products at Maker Faire in NYC.

Tomorrow morning, if you come to the Arduino tent, you will be able to see:

<strong>Arduino 1.0</strong>, we finally froze the Arduino API, the IDE and the layout of the boards. We’ve made some minor additions to the Arduino connectors to make them more flexible. Tomorrow you will be able to download the release candidate and in 1 month of frantic testing with the community, the platform will be ready and stable.

<strong>Arduino Leonardo</strong>, a low cost Arduino board with the Atmega32u4. It has the same shape and connectors as the UNO but it has a simpler circuit. On the software side it has a nifty USB driver able to simulate a mouse , a keyboard, a serial port (with more drivers coming later). As usual for Arduino, everything will be released as open source (Core, Bootloader, Hardware).

<strong>Arduino Due,</strong> a major breakthrough for Arduino because we’re launching an Arduino board with a 32bit Cortex-M3 ARM processor on it. We’re using the SAM3U processor from ATMEL running at 96MHz with 256Kb of Flash, 50Kb of Sram, 5 SPI buses, 2 I2C interfaces, 5 UARTS, 16 Analog Inputs at 12Bit resolution and much more.

Instead of just releasing the finished platform we are opening the process to the community early on. We’re going to be demoing the board and giving away some boards to a selected group of developers who will be invited to shape the platform while it’s been created. After Maker Faire, we will begin selling a small batch of Developer Edition boards on the Arduino store (store.arduino,cc) for members of the community who want to be join the development effort. We plan a final and tested release by the end of 2011

<strong>Arduino Wifi Shield.</strong> It adds Wi-Fi communication capabilities to any Arduino. Instead of using any of the classic WiFi modules on the market we wanted to have something that will provide the maximum level of hackability to the user. The shield is based on a wifi micro module made by H&D Wireless coupled with a powerful AVR32 processor that carries the full TCP-IP stack leaving room to add your own protocols and customisations. We’ve also worked hard to make sure that you will be able to migrate your code from the Ethernet Shield with minor changes.

We’re also going to show some prototypes of new platforms we’ve been working on: We have robots, new IDEs and more.

It has been a crazy few months and we want to thank ATMEL very much the support that we got on all the new products.

Come over to Maker Faire and have a look for yourself!

지난 9월 17, 18일 뉴욕의 [Make Fair](http://makerfaire.com/)에서 아두이노는 자신들의 신제품 출시 계획을 발표했다.
<strong>Arduino 1.0</strong>
API, IDE가 드리어 1.0버젼을 달았다. 커뮤니티에서 1달여간의 추가적인 테스트를 거쳐 최종적으로 fix될 예정
[http://code.google.com/p/arduino/wiki/Arduino1](http://code.google.com/p/arduino/wiki/Arduino1) 에서 다운로드 가능하다.

<strong>Arduino Leonardo</strong>
Atmega32u4를 사용한 저가 보드. [Atmega32u4](http://www.atmel.com/dyn/products/product_card.asp?category_id=163&family_id=607&subfamily_id=760&part_id=4317)는 32KB의 작은 용량의 MCU이나 USB device기능을 가지고 있다. 따라서 USB host 에 연결하여 여러가지 응용제품이 만들어 질 것 같다.

<strong>Arduino Due</strong>
이번 발표에서 가장 큰 변화이고 비중이 높은 내용이다. 즉 기존의 AVR 8bit를 뛰어넘어 CortexM3 코아인 [SAM3U](http://www.atmel.com/dyn/products/product_card.asp?part_id=4562)를 채택했는데, [SAM3U](http://www.atmel.com/dyn/products/product_card.asp?part_id=4562) 계열중 가장 고사양 파트인 SAM4U4E를 사용한다. 그리고 최종 제품을 다 만들기 전에 제품화의 과정을 커뮤니티와 공유하고 함께 만들어갈 것을 얘기하고 있다. 위 사진에서 처럼 보드는 기존 아두이노 Mega2560 보드의 형태이다.

역시 아두이노의 최대 강점은 그들이 쌓아놓은 커뮤니티의 힘인데 이것을 100%활용하겠다는 의지이다. 더불어 최근 [Open Hardware 트랜드에](http://liketheocean.tistory.com/111)뛰어든 [Microchip의 ChipKit](http://liketheocean.tistory.com/113)을 견제하고 임 STM32로 Open Hardware보드를 만든 [Leaflab](http://leaflabs.com/)을 견제하는 측면이 있다. 사실 그동안 8 비트 AVR의 한계로 개발자들의 많은 요구가 있었을 것 같은데, 이런 요구에 부응하는 전략이 될 것 같다.
그렇다면 기존 Arduino의 개발환경에서 CortexM3 계열까지 지원을 하겠다는 의미이고, 기존의 AVR 기반의 소프트웨어 라이브러리들이 CortexM3로 포팅이 될 것 이다.

<strong><em>그렇다면 쉴드들은?</em></strong>
아두이노의 Ethernet 쉴드 및 클론들의 아두이노 호환 쉴드들은 당분간 사용이 되겠고 관련 라이브러리들이 마찬가지로 SAM3U에 맞게 포팅이 되겠다. 하지만 Ethetnet의 경우 SAM3U의 performance로 볼때 충분히 software stack을 돌릴 수 있으므로 W5100을 사용하지 않는 MAC/PHY로만 구성된 쉴드가 나올수 있겠다. 왜냐면 이 분야의 엔지니어들의 습성상 자기가 모든 부분을 건드릴 수 있는 플랫폼을 좋아하기 때문이다.

<strong>Arduino WiFi shield</strong>
스웨덴 업체인 [H&D wireless](http://www.hd-wireless.se/)의 제품은 AVR32를 기반으로 하는 무선랜 솔루션이다. 즉 이미 AVR에 익숙한 아두이노 사용자들은 AVR32를 마음대로 수정해서 자기가 원하는 형태의 무선랜 모듈 쉴드를 가질 수 있다. 즉 좀 전에 위에서 언급한 대로 사용자가 최대한 제품을 건드릴 수 있는 여지를 만들어 놓았다. <strong>maximum level of hackability to the user.</strong>
