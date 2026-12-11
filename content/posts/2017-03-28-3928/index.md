---
title: "CP2104 레퍼런스 회로도"
date: 2017-03-28T09:52:29Z
lastmod: 2017-03-28T09:53:44Z
slug: "3928"
categories: ["3D Printer", "Infomation", "Development"]
tags: ["serial to USB", "CP2104", "CP21xx"]
wp_id: 3928
orig_link: "http://openmicrolab.com/cp2104-%eb%a0%88%ed%8d%bc%eb%9f%b0%ec%8a%a4-%ed%9a%8c%eb%a1%9c%eb%8f%84/"
missing_images: 0
---

[CP2014](https://www.silabs.com/documents/public/data-sheets/cp2104.pdf)는 USB to UART bridge 칩이며, 데이터 시트에 보면 다음과 같은 레퍼런스 회로가 있다. REGIN 핀은 레귤레이터 입력핀인데, 이 회로도에서는 여기에 VBUS핀과 같이 연결을 해 놓고 있다. CP2104의 TX, RX가 시스템의 MCU의 RX, TX와 연결이 되어 있는 경우에는 일반적으로는 USB 케이블을 연결하는 순간 VBUS와 REGIN에 전압이 가해지면서CP2104의 TX값이 low로 되면서 시스템 MCU의 RX값이 바뀌게 된다. 따라서 시리얼 입력을 처리하는 루틴이 제대로 동작을 하지 않을 수 있다. <strong>해결책은 REGIN의 입력을 VBUS가 아닌 시스템 전원으로 바꾸면 해결이 된다.</strong>
![](cp2104_ref_rd71es.png)
