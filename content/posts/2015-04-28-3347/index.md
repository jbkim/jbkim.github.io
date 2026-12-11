---
title: "아두이노 Serial to USB 사용하기"
date: 2015-04-28T06:50:34Z
lastmod: 2015-05-18T06:55:15Z
slug: "3347"
categories: ["Arduino", "Open Source Hardware", "Development"]
tags: ["Arduino", "아두이노", "bootloader", "serial to USB"]
wp_id: 3347
orig_link: "http://openmicrolab.com/%ec%95%84%eb%91%90%ec%9d%b4%eb%85%b8-serial-to-usb-%ec%82%ac%ec%9a%a9%ed%95%98%ea%b8%b0/"
missing_images: 0
---

원본소스는 Mac에서 \\Resource\\Java\\hardware\\arduino\\firmware\\atmegaxxu2 아래에 있다. arduino-usbdfu 또는 arduino-usbserial 를 사용한다. 이 소스에는 USB 프레임워크인 [LUFA](http://www.fourwalledcubicle.com/LUFA.php)(Lightweight USB Framework for AVRs)가 빠져있으므로 [http://www.fourwalledcubicle.com/LUFA.php](http://www.fourwalledcubicle.com/LUFA.php) 에서 다운로드한다. 다운로드한 LUFA 폴더를 arduino-usbserial 폴더와 같은 위치에 복사한다.

make 파일에서 다음과 같은 내용을 수정한다.

> <strong>LUFA\_PATH</strong>
>
> \# Path to the LUFA library
>
> LUFA\_PATH = ../
>
> <strong>MCU</strong>
>
> MCU = at90usb162 #atmega16u2와 pin to pin 호환임

컴파일된 hex파일은 avr isp등으로 write하면 된다.

이렇게 작업한 내용은 [https://github.com/jbkim/usbserial](https://github.com/jbkim/usbserial)
