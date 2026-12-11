---
title: "Migrating from version 4.x to version 5.x"
date: 2011-01-28T05:37:31Z
lastmod: 2013-06-07T14:07:45Z
slug: "1739"
categories: ["Development", "Tool"]
tags: ["iar", "STM32", "CMSIS", "CortexM3", "EWARM"]
wp_id: 1739
orig_link: "http://openmicrolab.com/migrating-from-version-4x-to-version-5x/"
missing_images: 1
---

EWARM 4.x =\> 5.0으로 갈아 타기위한 가이드 문서입니다.

cfile27.uf.173906564D425352191FFC.pdf
<em>(원본 이미지 유실)</em>
소스를 그룹별로 정리를 해서 프로젝트를 만들었는데,
-. CMSIS – ARM의 CMSIS 관련 소스
-. EWARMv5.4 – CMSIS에서 지원하는 device 중 ST 라이브러리 소스
사용하는 디바이스에 맞는 소스를 넣어준다.

– startup\_stm32f10x\_ld\_vl.s: for STM32 Low density Value line devices
– startup\_stm32f10x\_ld.s: for STM32 Low density devices
– startup\_stm32f10x\_md\_vl.s: for STM32 Medium density Value line devices
– startup\_stm32f10x\_md.s: for STM32 Medium density devices
– startup\_stm32f10x\_hd\_vl.s: for STM32 High density Value line devices
– startup\_stm32f10x\_hd.s: for STM32 High density devices
– startup\_stm32f10x\_xl.s: for STM32 XL density devices
– startup\_stm32f10x\_cl.s: for STM32 Connectivity line devices

-. StdPeriph\_Driver – ST에서 제공하는 페리페럴 드라이버 소스, 사용하는 드라이버 만 올리면 된다.
-. USER – 이건 사용자 소스
