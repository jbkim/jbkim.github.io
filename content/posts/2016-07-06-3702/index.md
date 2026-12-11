---
title: "맥 ISO 이미지를 부팅용 USB로 복사하기"
date: 2016-07-06T08:18:53Z
lastmod: 2016-07-06T08:18:53Z
slug: "3702"
categories: ["Tip"]
tags: ["맥", "ISO 이미지", "맥 부팅용 USB"]
wp_id: 3702
orig_link: "http://openmicrolab.com/%eb%a7%a5-iso-%ec%9d%b4%eb%af%b8%ec%a7%80%eb%a5%bc-%eb%b6%80%ed%8c%85%ec%9a%a9-usb%eb%a1%9c-%eb%b3%b5%ec%82%ac%ed%95%98%ea%b8%b0/"
missing_images: 0
---

<strong>ISO파일을 img파일로 변환</strong>

> hdiutil convert -format UDRW -o OSX-Mavericks.img OSX-Mavericks.iso

OS X 는 자동적으로 확장자를 .dmg 로 한다. 즉 OSX-Mavericks.img.dmg

diskutil list를 실행하여 USB 메모리 스틱이 어떤 디바이스에 할당됐는지 확인하고 다음과 같이 unmount를 한다.

> diskutil unmountDisk /dev/disk2

<strong>디스크 이미지를 복사</strong>

> sudo dd if=OSX-Mavericks.img of=/dev/rdisk2 bs=1m

Disk Utility.app’ 를 실행하여 드라이버를 unmount

diskutil eject /dev/disk2 를 실행하고 USB 메모리 스틱을 물리적으로 분리

<em>\*위 글에서 OSX-Mavericks.iso가 맥용 이미지 파일이고, USB 메모리 스틱은 /dev/disk2에 있다고 가정</em>
