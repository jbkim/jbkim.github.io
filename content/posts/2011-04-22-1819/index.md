---
title: "MCU 오동작 방지 : 위치독 사용법"
date: 2011-04-22T06:26:58Z
lastmod: 2013-06-07T14:03:50Z
slug: "1819"
categories: ["Infomation", "Development"]
tags: ["watch dog timer", "WDT", "워치독 사용법"]
wp_id: 1819
orig_link: "http://openmicrolab.com/mcu-%ec%98%a4%eb%8f%99%ec%9e%91-%eb%b0%a9%ec%a7%80-%ec%9c%84%ec%b9%98%eb%8f%85-%ec%82%ac%ec%9a%a9%eb%b2%95/"
missing_images: 1
---

외부의 노이즈나 어떤 원인에 의해 MCU의 오동작을 방지하기 위한 기법에 대한 Application Note입니다.
가장 기본적으로 WatchDog Timer(WDT)를 사용하는 방법이 있는데, 중요한 것은 이것을 잘 써야 합니다.

<strong>-. WDT는 프로그램이 시작하면서 바로 Enable해야 하며,
-. Refresh 시켜주는 루틴이 인터럽트 서비스 루틴에 들어 있으면 안됩니다.</strong>

<em>(원본 이미지 유실)</em>

보다 신뢰성있는 동작을 위한 다른 S/W적인 기법들이 많이 있는데 한번 확인해 보시기 바랍니다.

SOFTWARE TECHNIQUES FOR IMPROVING MICROCONTROLLER EMC PERFORMANCE



cfile26.uf.133B8D4D4DB11F6F078FE2.pdf
