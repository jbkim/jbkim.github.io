---
title: "Mac OSX에 nRF52 개발 환경 설정하기"
date: 2019-08-11T13:02:07Z
lastmod: 2019-08-12T03:21:35Z
slug: "4602"
categories: ["ARM"]
tags: ["nordic", "nrf"]
wp_id: 4602
orig_link: "http://openmicrolab.com/mac-osx%ec%97%90-nrf52-%ea%b0%9c%eb%b0%9c-%ed%99%98%ea%b2%bd-%ec%84%a4%ec%a0%95%ed%95%98%ea%b8%b0/"
missing_images: 0
---

2년전에 작업한 Mac OS X에 [nRF51 개발 환경 설정하기 포스팅](/2017/01/3845/)을 보면서 nRF52 환경을 설정하다가 달라진 점이 있어서 다시 쓰게된 포스팅.

개념은 다음과 같다. 1) gcc 와 툴체인 설치 2) OSX용 nRF5x Command Line Tools 설치 3) SDK 설치. 이 과정에서 gcc 실행파일 위치를 bash\_profile에 입력하고, SDK의 gcc 컴파일 설정을 이에 맞게 하면 된다.

### gcc 와 툴체인 설치

여기에서 최신 버전 [다운로드](https://developer.arm.com/tools-and-software/open-source-software/developer-tools/gnu-toolchain/gnu-rm/downloads) 및 다음과 같이 압축을 푼다. 설치 위치는 크게 중요하지 않다. 만약 이전에 설치를 했을 경우 ~/usr/local/bin 아래 설치를 했을 수도 있음.

> $ mkdir /usr/local/
> $ tar -xjf gcc-arm-none-eabi-8-2019-q3-update-mac.tar.bz2 -C /usr/local/

### nRF5x Command Line Tools [다운로드](https://infocenter.nordicsemi.com/index.jsp?topic=%2Fug_getting_started%2FUG%2Fcommon%2Fnordic_tools.html&cp=1_0_1) 및 설치

위 gcc경로와 nrfjprog, mergehex의 경로를 bash\_profile 입력한다.

> export PATH=/usr/local/gcc-arm/gcc-arm-none-eabi-8-2019-q3-update/bin:$PATH
> export PATH=/usr/local/bin:/usr/local/sbin:/usr/local/nrfjprog:$PATH

### [SDK 다운로드](https://infocenter.nordicsemi.com/index.jsp?topic=%2Fcom.nordic.infocenter.sdk5.v15.3.0%2Fgetting_started_examples.html) 및 설치

components/toolchain/gcc/Makefile.posix 파일을 다음과 같이 수정한다. GNU\_VERSION은 다음과 같이하면 알 수 있다.

> $ arm-none-eabi-gcc –version
>
> GNU\_INSTALL\_ROOT := /usr/local/gcc-arm-none-eabi-8-2019-q3-update/bin/
> GNU\_VERSION := 8.3.1
> GNU\_PREFIX := arm-none-eabi

### 컴파일 및 다운로드

example 폴더의 예제를 컴파일 및 다운로드 해 본다. 참고로 PCA10040 보드가 nRF52832칩을 사용한 보드이니 이 에제를 사용해야 함.

nRF52832-MDK를 사용할 경우에는 nRF SDK를 nRF52832-MDK를 설치한 위치에 nrf\_sdks 아래 copy를 하고, make 파일을 수정해야 한다. 그리고 다운로드를 위해 [pyocd](https://github.com/makerdiary/nrf52832-mdk#using-pyocd)도 설치해야 함.

> $ make
> $ make flash

<strong>참고</strong> : [https://wiki.makerdiary.com/nrf52832-mdk/nrf5-sdk/](https://wiki.makerdiary.com/nrf52832-mdk/nrf5-sdk/)
