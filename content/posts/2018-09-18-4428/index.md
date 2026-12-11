---
title: "OpenSDA 인터페이스"
date: 2018-09-18T06:54:00Z
lastmod: 2018-09-18T06:54:47Z
slug: "4428"
categories: ["ARM", "Development"]
tags: []
wp_id: 4428
orig_link: "http://openmicrolab.com/opensda-%ec%9d%b8%ed%84%b0%ed%8e%98%ec%9d%b4%ec%8a%a4/"
missing_images: 0
---

OpenSDA는 open-standard 시리얼 디버거 어댑터로 MSD Bootloader 및 USB CDC기능을 가진다.

![](OpenSDA_ew7268.png)

NXP, Freescale사의 보드의 경우 [P&E micro](http://www.pemicro.com/opensda/)사의 솔루션이 들어가 있는데 보드에 오래된 bootloader가 들어가 있으면 업데이트를 해야하며 다음과 같은 순서로 업데이트를 한다. 어떤 OS에서는 캐쉬기능 때문에 파일을 넣어도 write가 안된 경우도 있고, [Windows8, Windows 10에서 문제](https://mcuoneclipse.com/2016/08/01/bricking_and_recovering_opensda_boards_in_windows_8_and_10/)가 있다고 하기도 함.

1. Unplug the USB cable (if attached).
2. Press and hold the Reset button.
3. Plug in a USB cable from a USB Host to the OpenSDA USB port.
4. Release the RESET/Bootloader button.
5. A removable drive will be visible in the host file system with a volume label of BOOTLOADER.

보드의 LED는 다음과 상태값을 가진다.

![](OpenSDA_LED_ehaeef.png)

### ![](OpenSDA_Version_q5dnyy.png)

### 참고

[https://mcuoneclipse.com/2014/11/01/illustrated-step-by-step-instructions-updating-the-freescale-freedom-board-firmware/](https://mcuoneclipse.com/2014/11/01/illustrated-step-by-step-instructions-updating-the-freescale-freedom-board-firmware/)
[https://mcuoneclipse.com/2016/06/26/how-to-recover-the-opensda-v2-x-bootloader/](https://mcuoneclipse.com/2016/06/26/how-to-recover-the-opensda-v2-x-bootloader/)
