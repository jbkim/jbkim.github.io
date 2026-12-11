---
title: "CMSIS-Cortex Microcontroller Software Interface Standard"
date: 2011-01-28T03:45:06Z
lastmod: 2013-06-07T14:07:07Z
slug: "1731"
categories: ["Development", "Semiconductor"]
tags: ["CMSIS", "CortexM0", "CortexM3"]
wp_id: 1731
orig_link: "http://openmicrolab.com/cmsis-cortex-microcontroller-software-interface-standard/"
missing_images: 0
---

## CMSIS – Cortex Microcontroller Software Interface Standard

![CMSIS - Cortex Microcontroller Software Interface Standard Image](http://www.arm.com/images/CMSIS_Logo.jpg)

최근 많은 칩 벤더들이 CortexM 시리즈의 칩들을 내놓고 있습니다. 코아는 같지만 다양한 메모리 옵션과 페리페럴들로 특화된 칩들이 나오고 있죠. 다양한 칩들이 나오다보니 ARM에서 CMSIS라는 CortexM 시리즈칩들의 하드웨어를 억세스하기위한 S/W 인터페이스를 만들었네요. 이것은 벤더에 무관하게 하드웨어를 추상화 시킨 레이어 입니다. 칩 벤더들이 좀 더 쉽게 자신들의 페리페럴 인터페이스 코드를 만들 수 있겠군요. CMSIS는 약 1K정도의 코드 메모리와 10바이트 미만의 램을 필요로 하답니다.10 Bytes RAM).

ARM에서 아래 보이는 칩 벤더 및 툴 벤더와 작업을 했다는데, ABC순서군요. ^^

[![Atmel](http://www.arm.com/images/CC_Atmel.gif)](http://www.arm.com/community/partners/display_company/rw/company/atmel/)[![Code Red](http://www.arm.com/images/CC_CodeRed.jpg)](http://www.arm.com/community/partners/display_company/rw/company/code-red-technologies/)[![Energy Micro](http://www.arm.com/images/CC_EnergyMicro.gif)](http://www.arm.com/community/partners/display_company/rw/company/energy-micro-as/)[![Freescale](http://www.arm.com/images/CC_Freescale.gif)](http://www.arm.com/community/partners/display_company/rw/company/freescale-semiconductor/) [![Hitex](http://www.arm.com/images/CC_Hitex.jpg)](http://www.arm.com/community/partners/display_company/rw/company/hitex-development-tools/)[![IAR](http://www.arm.com/images/CC_IAR.jpg)](http://www.arm.com/community/partners/display_company/rw/company/iar-systems/) [![Keil](http://www.arm.com/images/CC_Keil.jpg)](http://www.arm.com/community/partners/display_company/rw/company/keil-tools-by-arm/) [![Micrium](http://www.arm.com/images/CC_Micrium.gif)](http://www.arm.com/community/partners/display_company/rw/company/micrium/) [![NXP](http://www.arm.com/images/CC_NXP.gif)](http://www.arm.com/community/partners/display_company/rw/company/nxp/) [![Segger](http://www.arm.com/images/CC_Segger.jpg)](http://www.arm.com/community/partners/display_company/rw/company/segger-microcontroller-gmbh-co-kg/) [![STMicroelectronics](http://www.arm.com/images/CC_STMicroelectronics.jpg)](http://www.arm.com/community/partners/display_company/rw/company/stmicroelectronics/) [![Texas Instruments](http://www.arm.com/images/CC_TexasInstruments.gif)](http://www.arm.com/community/partners/display_company/rw/company/texas-instruments/)[![Toshiba](http://www.arm.com/images/CC_Toshiba.gif)](http://www.arm.com/community/partners/display_company/rw/company/toshiba-america-electronic-components/)

ARM에서는 이 CMSIS를 Ethernet, SD/MMC, 디버그 인터페이스 같은 미들웨어 레이어까지 확장할 계획이라고 하니 S/W 개발자 측면에서는 점점더 개발이 쉬워지는 느낌은 있으나, 기술의 겉만 보고 핵심은 파악하지 못하는 개발자가 많이 생길 것 같은 우려도 동시에 되는 군요.
