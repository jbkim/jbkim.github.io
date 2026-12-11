---
title: "Ultimaker 3 내부 구성"
date: 2017-02-20T06:24:56Z
lastmod: 2017-02-20T06:24:56Z
slug: "3903"
categories: ["3D Printer", "임베디드 리눅스"]
tags: ["3d printer", "Ultimaker 3", "UM3", "Ultimaker 3 내부 구성"]
wp_id: 3903
orig_link: "http://openmicrolab.com/ultimaker-3-%eb%82%b4%eb%b6%80-%ea%b5%ac%ec%84%b1/"
missing_images: 0
---

<em>(다른 사이트 이미지라 옮기지 않음: <a href="http://d2py9w124w2itd.cloudfront.net/photo/topic/1920x1080/5804d6818123d/Ultimaker_3_Release.jpg">원래 주소</a>)</em>

<strong>Ultimaker 3의 특징 – [Ultimaker 3 Spec.](https://d2py9w124w2itd.cloudfront.net/src/media/data/pdf/products/um3/Ultimaker_3_specification_sheet.pdf)</strong>

- 듀얼 노즐:서포트를 쉽게 제거하기 위해 물에 녹는 재질의 필라멘트 사용가능
- 쉽게 교체 가능한 노즐
- 향상된 쿨링 시스템
- 상태를 나타내는 LED
- Wi-Fi & USB stick 지원: Wi-Fi는 Local에서만 지원된다.
- 카메라 지원
- Active bed leveling

<strong>Ultimaker 3 내부 구성![](UM3_Internal_ifnqqi.png)</strong>

<strong>A20 LIME2 Linux보드 & ATmega 보드</strong>

위 블럭다이어그램에서 보듯이기존 UM2의 경우에는 메인보드에 ATmega2560칩이 있었으나, UM3는 Connectivity를 추가하기 위해 [A20 LIME2 Linux보드](https://www.olimex.com/Products/OLinuXino/A20/A20-OLinuXIno-LIME2/)가 메인이 되고, 기존의 Atmega보드는 실시간 처리가 필요한 모터제어에만 사용이 되었다. 이 보드에 카메라 및 WiFI, Ethernet, USB Host, NFC 리더가 있는데, NFC리더는 필라멘트에 붙어 있는 NFC 테그를 태깅하기 위해 사용이 된다. WiFi의 경우 USB to WiFI 동글이 사용되는데, 앱을 확인해 보니 Local network에서만 사용이 된다.

<strong>프린터 헤드 보드</strong>

레벨링을 위한 센서 / 쿨링팬 / LED 제어 / 노즐의 온도 컨트롤 및 사용시간 체크를 위한 EEPROM이 있다.

<strong>네트웍을 통한 원격제어</strong>

REST API를 사용해서 원격 제어가 가능하다. 즉 http://10.180.1.209/api/v1/system/hostname 이런 형태로.. 관련 내용은 [https://ultimaker.com/en/community/23283-inside-the-ultimaker-3-day-2-remote-access-part-1](https://ultimaker.com/en/community/23283-inside-the-ultimaker-3-day-2-remote-access-part-1) 에서 확인할 수 있다.

<strong>참고자료</strong>

- [https://ultimaker.com/en/community/23401-inside-the-ultimaker-3-day-4-electronics](https://ultimaker.com/en/community/23401-inside-the-ultimaker-3-day-4-electronics)
