---
title: "J-link 인터페이스"
date: 2017-01-31T05:03:07Z
lastmod: 2017-01-31T05:04:50Z
slug: "3877"
categories: ["ARM", "Bluetooth", "Development"]
tags: ["JTAG", "J-LINK", "SWD", "J-link 인터페이스"]
wp_id: 3877
orig_link: "http://openmicrolab.com/j-link-%ec%9d%b8%ed%84%b0%ed%8e%98%ec%9d%b4%ec%8a%a4/"
missing_images: 0
---

Segger사의 [J-link 디버거](https://www.segger.com/jlink-debug-probes.html)는 JTAG과 SWD인터페이스를 제공한다.

<strong>JTAG pin-out</strong>

![](JLink_Interface_Pinout_JTAG_ehkrff.png)

SWD를 사용하기위해서는 위 20핀에서 필요한 4핀만 연결하면 된다. 여기서 <strong>VTref신호는 디버거에서 타겟보드의 전압을 체크하고 전압레퍼런스로 사용하기 때문에 타겟 보드의 전원을 연결하고, 프로그래밍을 할 MCU의 전압과 연결해야 한다. 그렇지 않을 경우 VTref is 0.xxxxV라고 에러메시지가 나면서 연결이 되지 않는다.</strong>

\*참고로 J-link와 같은 디버거를 DIY형태로 개발을 해서 OSHW로 판매를 하는 것이 있다. [OSHChip\_CMSIS\_DAP\_V1.0](http://oshchip.org/products/OSHChip_CMSIS_DAP_V1.0_Product.html)

![](JLink_Interface_Pinout_SWD__org_cgyloy.png)

![](SEGGER_-_The_Embedded_Experts_-_J-Link_Debug_Probes_-_General_Info_-_Interface_description_e6hsuz.png)

참고: [https://www.segger.com/interface-description.html](https://www.segger.com/interface-description.html)
