---
title: "아두이노 & 이클립스 (Arduino & Eclipse)"
date: 2014-11-25T06:07:29Z
lastmod: 2014-11-25T06:07:29Z
slug: "3231"
categories: ["Open Source Hardware", "Development", "Tool"]
tags: ["Arduino", "아두이노", "이클립스", "Eclipse"]
wp_id: 3231
orig_link: "http://openmicrolab.com/%ec%95%84%eb%91%90%ec%9d%b4%eb%85%b8-%ec%9d%b4%ed%81%b4%eb%a6%bd%ec%8a%a4-arduino-eclipse/"
missing_images: 0
---

지난번 포스팅 [‘이클립스(Eclipse)에서 아두이노(Arduino)사용하기’](/2014/08/3103/) 은 이클립스에서 플러그인을 설치해서 아두이노를 사용하는 것이었다. 하지만 아두이노는 command line에서 컴파일을 지원하므로 이런 플러그인 없이도 make 파일의 위치, 컴파일러 정보등만 이클립스에 설정하면 사용이 가능하다.

### 1. 프로젝트 만들기

File \> New \> Makefile Project with Existing Code를 선택후 Project Name을 설정하고 Existing Code Location을 설정한다.

### 2. Project Properties

C/C++ Build항목에서 Build location의 Build directoty 설정은 makefile이 있는 위치를 지정한다.

C/C++ General 항목의 Path and Symbols에서 Include할 폴더들을 입력하고 Symbol에도 미리 정의돼야 할 심볼을 입력한다.

### 3. MakeFile

정작중요한 것은 MakeFile이다. 여기에 제대로된 설정이 되어 있는지 확인해야 함.![](eclipse_arduino.png)
