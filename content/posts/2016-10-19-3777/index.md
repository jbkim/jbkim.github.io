---
title: "AstroPrint 분석"
date: 2016-10-19T09:17:40Z
lastmod: 2016-10-19T09:43:06Z
slug: "3777"
categories: ["3D Printer"]
tags: ["3D Printing", "AstroPrint", "Octoprint", "Wireless 3D printing"]
wp_id: 3777
orig_link: "http://openmicrolab.com/astroprint-%eb%b6%84%ec%84%9d/"
missing_images: 0
---

원격 3D프린팅을 지원하는 기기인 [AstroPrint](https://www.astroprint.com/) 분석

<strong>1. 가격</strong>

- AstroPrint에서 파는 기기 – $149
- Raspberry Pi 세트: $65
- 지원하는 카메라: $30 ~ $68 (라즈베리용 카메라는 지원하지 않음)
- 따라서 카메라 포함 가격은 $95 ~ $217 정도

<strong>2. 카메라</strong>

- 카메라는 리눅스를 지원하는 USB카메라(Video for Linux v2)이어야 하며 웹에서 카메라 스트리밍을 보는 형태라서(WebRTC) FireFox, Chrome and Opera에서만 영상을 볼 수 있음
- pcDuino 기반의 AstroPrint는 스트리밍 지원 안됨. 즉 Raspberry Pi기반만 웹 스트리밍 지원.
- [WebRTC의 한계](http://iswebrtcreadyyet.com/): 브라우저 지원

<strong>참고 자료:</strong> [https://blog.astroprint.com/live-video-streaming-is-now-available-on-astroprint/](https://blog.astroprint.com/live-video-streaming-is-now-available-on-astroprint/)
