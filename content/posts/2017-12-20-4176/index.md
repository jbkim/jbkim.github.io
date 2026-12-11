---
title: "Eagle CAD 4층 기판 설정"
date: 2017-12-20T05:39:29Z
lastmod: 2018-01-22T07:14:27Z
slug: "4176"
categories: ["PCB"]
tags: ["Eagle CAD", "4층", "4 layer"]
wp_id: 4176
orig_link: "http://openmicrolab.com/eagle-cad-4%ec%b8%b5-%ea%b8%b0%ed%8c%90-%ec%84%a4%ec%a0%95/"
missing_images: 0
---

Eagle CAD는 기본이 2층이라서 4층이상의 PCB설계시 설정변경이 필요하다. 아래그림과 같이 DRC메뉴의 Layers에서 Setup항목의 설정을 (1\*16)에서 \[2:(1\*(2\*3)\*16):3\]으로 변경을 한다. 그러면 레이어가 추가가 된다.

![](eagle_4Layer_vwdhqm.png)

<strong>참고</strong>: [http://brc-electronics.nl/Generalfiles/Report2.pdf](http://brc-electronics.nl/Generalfiles/Report2.pdf)
