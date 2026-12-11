---
title: "Raspberry Pi에서 슬라이싱하기"
date: 2018-05-05T03:51:23Z
lastmod: 2018-05-05T03:51:23Z
slug: "4294"
categories: ["3D Printer"]
tags: ["Raspberry Pi", "Octoprint", "3Dprint"]
wp_id: 4294
orig_link: "http://openmicrolab.com/raspberry-pi%ec%97%90%ec%84%9c-%ec%8a%ac%eb%9d%bc%ec%9d%b4%ec%8b%b1%ed%95%98%ea%b8%b0/"
missing_images: 0
---

![](RPI_Sclicing_mqdbyg.png)

Octoprint는 크로스플랫폼을 지원하며, Raspberry Pi를 기본적으로 지원한다. 이 [기사](https://hackaday.com/2018/05/03/3d-printering-which-raspberry-pi-is-best-at-slicing-in-octoprint/)에서는 3가지 종류의 Raspberry Pi에서 슬라이싱 테스트를 했는데, 결론은 다음과 같다.

> There’s simply no competition between a modern desktop or laptop processor and the comparatively dinky ARM chip used in the Raspberry Pi. Which is why you should <em>really</em> just slice your models on the computer and send the resulting G-Code to OctoPrint over the network. That’s the intended workflow, and it really does make a lot more sense than forcing the Pi to labor over a task it’s clearly not cut out for. If the results of this test have shown anything, it’s that slicing on the Pi is a time consuming process no matter which model you buy.

<strong>즉 슬라이싱은 PC에서하고, Octoprint는 Gcode를 네트워크로 전달하는 역할만 하도록…</strong>
