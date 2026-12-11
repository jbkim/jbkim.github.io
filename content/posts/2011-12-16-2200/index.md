---
title: "STM32 Journal"
date: 2011-12-16T07:04:14Z
lastmod: 2013-06-07T14:06:11Z
slug: "2200"
categories: ["Development", "Network"]
tags: ["Ethernet", "STM32", "STM32F4", "uC/TCP-IP"]
wp_id: 2200
orig_link: "http://openmicrolab.com/stm32-journal/"
missing_images: 3
---

ST에서 발간하는 STM32 Journal 첫호입니다.

<em>(원본 이미지 유실)</em>

cfile24.uf.190D3B4B4EEAEA973742D8.pdf

주로 새로 출시한 STM32 F4에 대한 설명이 있습니다.

Connectivity쪽 자료를 보면 아래 그림과 같은 테이블이 나옵니다.

아래 테이블을 보면 MCU에서 초당 처리해야할 패킷의 수가 수치적으로 나와 있습니다. 당연히 한 패킷당 바이트수가 작을 수록 처리해야할 패킷의 수가 많습니다. 100Mbps의 경우는 10Mbps의 경우의 10배이고…
그리고 괄호안의 수치는 각 Bandwidth를 만족하기위한 1 패킷을 처리하기 위해 걸리는 시간입니다.
즉 MCU가 최소한 이정도 성능이 있어야 10M, 100Mbps를 만족한다는 것인데…
<em>(원본 이미지 유실)</em>
uC/TCP-IP 스텍을 사용시 zero copy 아키텍쳐를 사용하여 dedicated memory에 비해 장점이 있다고 설명을 합니다.
<em>(원본 이미지 유실)</em>
