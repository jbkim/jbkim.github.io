---
title: "Auto-MDIX의 동작 원리"
date: 2010-09-17T12:36:44Z
lastmod: 2014-01-29T09:26:14Z
slug: "1664"
categories: ["Infomation", "Development"]
tags: ["PHY", "이더넷", "Auto-MDIX", "PHY 테스트", "맥잭"]
wp_id: 1664
orig_link: "http://openmicrolab.com/auto-mdix%ec%9d%98-%eb%8f%99%ec%9e%91-%ec%9b%90%eb%a6%ac/"
missing_images: 2
---

<strong>Auto-MDIX</strong> 란 <strong>Automatic Medium Dependent Interface Crossove</strong>r 를 의미하며 HP에 의해 개발된 Network 기술입니다. [<strong>HP사의 Auto-MDIX기술 소개 페이지</strong>](http://www.hp.com/hpinfo/abouthp/iplicensing/automdix.html)

이더넷 케이블의 형태는 TX/RX 를 기준으로 볼 때TX/RX가 서로 바뀌어져 있는 <strong>Crossover Cable(TX-RX, RX-TX)</strong>과 <strong>Straight Cable (TX-TX, RX-RX)</strong>로 나뉘어집니다.

각각의 네트워크 디바이스들의 통신은 TX(노드 A)-RX(노드 B) / RX(노드 A)-TX(노드 B)의 연결을 통해서 가능하기 때문에 Straight Cable 로 연결을 하면 통신이 불가능합니다.

하지만 연결된 노드에서 TX와 RX를 전기적으로 서로 바꿔줄수 있는 기능이 있다면 Straight Cable을 사용해도 상호간의 통신이 가능하며 이를 Auto-MDIX라고 합니다. 요즘 나오는 대부분의 네트워크 카드나 노트북에에서는 이 기능을 지원하죠.

<em>(원본 이미지 유실)</em>

임베디스 네트워크시스템에서 이 기능을 사용하기 위해서는 Auto-MDIX를 지원하는 PHY를 사용하고 대칭적(symmetrical)인 구조를 가지는 트랜스포머를 사용해야 합니다. 즉 다음과 같은 구조를 같는 트랜스포머 또는 맥잭을 사용해야 합니다.

트랜스포머가 내장된 UDE사의 RDA-125BAG1A 맥잭

<em>(원본 이미지 유실)</em>

그럼 링크 파트너끼리 어떻게 이것을 설정할까요? 2가지 경우의 수가 있을 수 있습니다. 한쪽만 Auto-MDIX를 지원하는 경우와 둘다 Auto-MDIX를 지원하는 경우.

전자는 쉽습니다. Auto-MDIX를 지원하는 쪽에서 MDI확인을 한후 MDIX확인을 하면 됩니다. 하지만 후자의 경우 양쪽에서 Auto-MDIX을 체크를 하고 최악의 경우 이 체크하는 주기까지 같으면 영원히 링크를 형성하지 못하는 경우도 있습니다.

따라서 IOT 테스트가 중요합니다. 관련글 읽기 <strong>[Take Advantage Of Fast Ethernet PHY Testing](http://electronicdesign.com/boards/take-advantage-fast-ethernet-phy-testing)</strong>

그리고 HP에서는 이런 문제를 피하기위해 스위칭 주기를 랜덤하게 하는 알고리즘을 내놓았습니다. <strong>[Automatic Crossover Algorithm](http://www.ieee802.org/3/ab/public/feb98/ddmdix1.pdf)</strong>
