---
title: "System Workbench for STM32"
date: 2018-03-01T09:04:19Z
lastmod: 2021-03-04T16:11:20Z
slug: "4221"
categories: ["ARM", "IoT", "Development", "Tool"]
tags: ["STM32", "이클립스", "System Workbench for STM32"]
wp_id: 4221
orig_link: "http://openmicrolab.com/system-workbench-stm32/"
missing_images: 0
---

System Workbench for STM32를 설치하는 방법은 2가지이다. 인스톨 프로그램으로 설치하는 방법과 기존에 설치되어 있는 이클립스에 설치하는 방법이 있다.

### <strong>인스톨 프로그램</strong>

- System Workbench for STM32를 [링크](http://www.openstm32.org/Downloading%2Bthe%2BSystem%2BWorkbench%2Bfor%2BSTM32%2Binstaller)에서 다운로드 한다.
- 다운로드 받은 바이너리 파일의 퍼미션을 수정후 파일을 실행한다.

> chmod 755 install\_sw4stm32.run then ./install\_sw4stm32.run

![](System_Workbench_for_STM32_wlfr7n.png)

문제는 이렇게 설치를 하다가 다음과 같은 에러메시지가 나오고 더 이상 진행이 되지 않는다.

![](error_nqiihq.png)

### <strong>이클립스에서 추가하는 방법</strong>

- 이클립스에서“Help \>\> Install New Software”를 선택
- http://ac6-tools.com/Eclipse-updates/org.openstm32.system-workbench.update-site-v2를 입력하고, 이름은 System Workbench for STM32 – Bare Machine edition으로 한다.

![](install_bo1tqe-1.png)

- 인스톨 전에 다음과 같이 맥의 게이트키퍼를 disable후 설치를 하고, 설치후 enable한다.

> #To disable
> sudo spctl –master-disable
> #To enable
> sudo spctl –master-enable

### 시작하기

- File -\> New -\> Project… -\> C/C++ -\> C Project
- 프로젝트 이름을 정하고, 프로젝트 타입은 AC6 STM32 MCU project를 선택한다.

![](setup_z2cjh1.png)

- 다음 스텝에서 프로그래밍을 할 보드를 선택한다.
- StdPeriph 또는 Cube Hal을 사용할 수 있다.

### 기타

- [Creating a new project](http://www.openstm32.org/Creating%2Ba%2Bnew%2Bproject)
- [Creating a custom board](http://www.openstm32.org/Creating%2Ba%2Bcustom%2Bboard)
- [Configuring build settings](http://www.openstm32.org/Configuring%2Bbuild%2Bsettings)
- [Creating debug configuration](http://www.openstm32.org/Creating%2Bdebug%2Bconfiguration)
- [Debugging a project](http://www.openstm32.org/Debugging%2Ba%2Bproject)
- [Importing an mbed program](http://www.openstm32.org/Importing%2Ban%2Bmbed%2Bprogram)
- [Importing a STCubeMX generated project](http://www.openstm32.org/Importing%2Ba%2BSTCubeMX%2Bgenerated%2Bproject)
- [Using CCM Memory](http://www.openstm32.org/Using%2BCCM%2BMemory)

### 참고

- [http://www.openstm32.org/HomePage](http://www.openstm32.org/HomePage)
- [Getting started with System Workbench for STM32](http://www.openstm32.org/Getting%2Bstarted%2Bwith%2BSystem%2BWorkbench%2Bfor%2BSTM32)
- [지원하는 보드의 종류](http://www.openstm32.org/Supported%2BSTM32%2Bboards)
