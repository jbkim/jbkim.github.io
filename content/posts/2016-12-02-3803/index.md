---
title: "MAC OSX에서 Wireshark를 사용한 무선랜 데이터 캡쳐"
date: 2016-12-02T09:05:52Z
lastmod: 2016-12-02T09:05:52Z
slug: "3803"
categories: ["Uncategorized"]
tags: ["wireshark", "와이어샤크", "wi-fi", "무선랜"]
wp_id: 3803
orig_link: "http://openmicrolab.com/mac-osx%ec%97%90%ec%84%9c-wireshark%eb%a5%bc-%ec%82%ac%ec%9a%a9%ed%95%9c-%eb%ac%b4%ec%84%a0%eb%9e%9c-%eb%8d%b0%ec%9d%b4%ed%84%b0-%ec%ba%a1%ec%b3%90/"
missing_images: 0
---

[Wireshark wiki](https://wiki.wireshark.org/CaptureSetup/WLAN#Mac_OS_X)에 monitor mode에 대한 설명이 나온다. 그런데 airport를 사용하는 내용이라서 별 의미가 없다. Wireshark에서 무선랜 데이터를 캡쳐하려면 monitor mode를 enable해야 하는데, 이 옵션은 윈도우즈를 오른쪽으로 많이 드래그를 해야 옵션을 찾을 수 있다. 그리고 link-layer를 802.11로 변경은 그냥 프로그램을 재실행하면 된다.

![](WireShark_Monitor_mode_sp2hzp.png)
