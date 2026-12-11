---
title: "Cura 2.1 open beta 버전 빌드"
date: 2016-04-21T06:03:26Z
lastmod: 2016-04-21T06:03:26Z
slug: "3645"
categories: ["3D Printer", "Open Source Hardware"]
tags: ["Mac OS X", "3d printer", "Cura", "큐라", "Cura 2.1 open beta", "Cura 빌드"]
wp_id: 3645
orig_link: "http://openmicrolab.com/cura-2-1-open-beta-%eb%b2%84%ec%a0%84-%eb%b9%8c%eb%93%9c/"
missing_images: 0
---

Ultimaker에서 기존 Cura와 다른 GUI를 가진 Cura를 개발해서 [베타버전](https://ultimaker.com/en/community/20538-cura-21-open-beta-has-been-released)을 내놓았다. 이유는

> This is the new, shiny frontend for Cura. daid/Cura is the old legacy Cura that everyone knows and loves/hates.
> We re-worked the whole GUI code at Ultimaker, because the old code started to become a unmaintainable

사실 daid의 Cura의 경우 맥에서의 빌드는 본인도 hell이라고 표현을 하는데, 이번 베타버전의 큐라를 빌드해 보니 스무스하게 빌드가 된다. 단 빌드 시간은 엄청나게 오래 걸린다.

![](Cura_Beta_d5kxbm.png)

### Mac에서의 빌드 방법

#### 필요한 파일들 설치

- xcode 설치
- cmake 설치 – brew install cmake
- openssl 설치 – brew install openssl
- brew link openssl –force
- gcc 설치 – brew install gcc

#### 빌드

- git clone git@github.com:Ultimaker/cura-build.git
- cd cura-build
- mkdir build
- cd build
- cmake ..
- make

#### 추가적인 머신 설정 방법

Json 파일을 만들어야 하는데, 맥에서의 파일 위치는 /Users/AteamRnd/Downloads/Cura.app/Contents/Resources/cura/resources/machines

[베타버전의 메뉴얼](https://ultimaker.com/en/resources/20406-installation-cura-2-1)

다른 OS에서의 빌드는 [링크](https://github.com/Ultimaker/cura-build)를 참고.

관련 내용: [https://ultimaker.com/en/resources/20511-change-machine-settings](https://ultimaker.com/en/resources/20511-change-machine-settings)
