---
title: "Cura 코드 수정 – Silab 디바이스 인식"
date: 2016-06-13T08:15:32Z
lastmod: 2016-06-13T08:15:32Z
slug: "3672"
categories: ["3D Printer", "Development"]
tags: ["3d printer", "Cura", "avrdude", "firmware update", "auto"]
wp_id: 3672
orig_link: "http://openmicrolab.com/cura-%ec%bd%94%eb%93%9c-%ec%88%98%ec%a0%95-silab-usb-serial-%eb%94%94%eb%b0%94%ec%9d%b4%ec%8a%a4-%ec%9d%b8%ec%8b%9d/"
missing_images: 0
---

기존 코드는 USB ACM디바이스들을 list에 넣어서 인식하도록 했는데, Silab 디바이스도 추가되도록 macineCOM.py 파일의 serialList 함수 수정.

<script src="https://gist.github.com/jbkim/910dc2e7f88748ef0eabd187aa6e18f9.js"></script>
