---
title: "Mac OS X에 nRF51 개발 환경 설정하기"
date: 2017-01-02T13:26:38Z
lastmod: 2019-08-06T03:24:55Z
slug: "3845"
categories: ["IoT", "Bluetooth"]
tags: ["bluetooth", "BLE", "nRF51822", "nordic"]
wp_id: 3845
orig_link: "http://openmicrolab.com/mac-os-x%ec%97%90-nrf51-%ea%b0%9c%eb%b0%9c-%ed%99%98%ea%b2%bd-%ec%84%a4%ec%a0%95%ed%95%98%ea%b8%b0/"
missing_images: 0
---

<strong>1. gcc 설치</strong>
[여기](https://launchpad.net/gcc-arm-embedded/+download)에서 다운로드 한다.

> $ mkdir /usr/local/gcc-arm
> $ tar -xjf gcc-arm-none-eabi-5\_4-2016q3-20160926-mac.tar.bz2 -C /usr/local/gcc-arm

<strong>2. nRF5x-Command-Line-Tools-OSX</strong>
[여기](http://www.nordicsemi.com/eng/Products/Bluetooth-low-energy/nRF51822)에서 다운로드 한다.
/usr/local/ 에 nrfjprog와 mergehex를 copy한다.

<strong>3. .bash\_profile 수정</strong>

> export PATH=/usr/local/bin:/usr/local/sbin:/usr/local/nrfjprog:$PATH

<strong>4. Segger Software and documentation pack for Mac OS X 설치</strong>
[여기](https://www.segger.com/jlink-software.html)에 패키지 파일이 있다.

<strong>5. SDK설치 및 Makefile.posix 파일 수정</strong>
[여기](http://www.nordicsemi.com/eng/Products/Bluetooth-low-energy/nRF51822) 또는 [여기](http://developer.nordicsemi.com/)에서 SDK를 다운로드 해서 원하는 곳에서 압축을 푼다.
components/toolchain/gcc/Makefile.posix 이 파일을 gcc 버전에 맞게 수정한다.

> GNU\_INSTALL\_ROOT := /usr/local/gcc-arm/gcc-arm-none-eabi-5\_4-2016q3
> GNU\_VERSION := 5.4.1
> GNU\_PREFIX := arm-none-eabi

<strong>6. 컴파일 및 확인</strong>
example 폴더 아래에서 make해서 hex 파일이 생성되는지 확인한다.

> $ make

<strong>7. 보드와 연결해서 다운로드가 되는지 확인한다.</strong>

> $ make flash

<strong>Nordic에서 출시한 보드</strong>

<em>(다른 사이트 이미지라 옮기지 않음: <a href="http://developer.nordicsemi.com/boards/nRF51/pca10028/V1.0.0/images/nRF51_PCA10028_top_small.jpg">원래 주소</a>)</em>

PCA10028

<em>(다른 사이트 이미지라 옮기지 않음: <a href="http://developer.nordicsemi.com/boards/nRF51/pca10031/V1.0.0/images/nRF51_PCA10031_top_small.jpg">원래 주소</a>)</em>

PCA10031

- 최근 버전의 GNU Arm Embedded Toolchain은 이 링크에서 다운로드 가능. [https://developer.arm.com/tools-and-software/open-source-software/developer-tools/gnu-toolchain/gnu-rm/downloads](https://developer.arm.com/tools-and-software/open-source-software/developer-tools/gnu-toolchain/gnu-rm/downloads)

<strong>참고</strong>
[https://devzone.nordicsemi.com/blogs/22/getting-started-with-nrf51-development-on-mac-os-x/](https://devzone.nordicsemi.com/blogs/22/getting-started-with-nrf51-development-on-mac-os-x/)
[https://aaroneiche.com/2016/06/01/programming-an-nrf52-on-a-mac/](https://aaroneiche.com/2016/06/01/programming-an-nrf52-on-a-mac/)
[http://www.nordicsemi.com/eng/Products/Bluetooth-low-energy/nRF51822](http://www.nordicsemi.com/eng/Products/Bluetooth-low-energy/nRF51822)
[Getting started with the nRF5 development kit](https://devzone.nordicsemi.com/tutorials/36/)
[https://devzone.nordicsemi.com/tutorials/](https://devzone.nordicsemi.com/tutorials/)
