---
title: "Dfu-util – Device Firmware Upgrade Utilities"
date: 2015-01-23T06:18:02Z
lastmod: 2015-01-23T06:18:02Z
slug: "3275"
categories: ["Development", "Tool"]
tags: []
wp_id: 3275
orig_link: "http://openmicrolab.com/dfu-util-device-firmware-upgrade-utilities/"
missing_images: 0
---

USB 인터페이스를 가지는 디바이스의 firmware를 업데이트 하는 툴

### Supported Devices

- [Openmoko Neo1973](http://wiki.openmoko.org/wiki/Neo_1973)
- [Openmoko Freerunner](http://wiki.openmoko.org/wiki/Neo_FreeRunner)
- [Leaflabs Maple](http://leaflabs.com/Maple)
- [OpenPCD and OpenPICC](http://www.openpcd.org/)
- [Qi Hardware ATUSB](http://downloads.qi-hardware.com/people/werner/wpan/web/) (use dfu-util 0.7)
- [Osmocom SIMtrace](http://bb.osmocom.org/trac/wiki/SIMtrace)
- Many devices using the [DfuSe DFU extension](http://dfu-util.sourceforge.net/dfuse.html) from ST, for instance:

  - [DSO nano](http://www.seeedstudio.com/depot/micro-digital-storage-oscilloscopedso-nano-p-512.html)
  - [Spark Core](https://www.spark.io/)
  - STM32F2/F3/F4 built-in bootloader
  - Some STR750-based devices, e.g. USB2CAN

맥에서는 Homebrew를 사용해서 다음과 같이 설치한다.

> “brew install dfu-util”

참고: [http://dfu-util.sourceforge.net/](http://dfu-util.sourceforge.net/)
