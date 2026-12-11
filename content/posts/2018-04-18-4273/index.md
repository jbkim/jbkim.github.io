---
title: "Ultimaker Cura의 구조"
date: 2018-04-18T02:40:59Z
lastmod: 2018-04-18T02:40:59Z
slug: "4273"
categories: ["3D Printer"]
tags: ["Cura", "Ultimaker Cura", "curaengine", "uranium"]
wp_id: 4273
orig_link: "http://openmicrolab.com/ultimaker-cura%ec%9d%98-%ea%b5%ac%ec%a1%b0/"
missing_images: 0
---

![](Cura__E1_84_80_E1_85_AE_E1_84_8C_E1_85_A9_d4qxno.png)

- Cura의 대부분은 Python으로 작성되어 있고, 인터페이스는 PyQt를 사용
- CuraEngine은 슬라이싱을 담당하고, C++로 작성
- [Cura](https://github.com/Ultimaker/Cura)와[CuraEngine](https://github.com/Ultimaker/CuraEngine)(슬라이싱 담당)의 통신에는 Arcus library를 사용.
- 즉 Cura에서 모델과 슬라이싱 옵션을 CuraEngine에 보내면 G-code를 리턴함
- [Uranium](https://github.com/Ultimaker/Uranium): 3D 관련 세팅, 3D-scenes을 위한 Python Framework
