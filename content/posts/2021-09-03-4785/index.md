---
title: "nRF52 Segger Embedded Studio 설정 – CMSIS Configuration Wizard"
date: 2021-09-03T05:58:01Z
lastmod: 2021-09-03T05:58:01Z
slug: "4785"
categories: ["IoT", "Bluetooth", "Infomation", "Development"]
tags: ["SES", "nrf52840", "Segger Embedded Studio", "CMSIS Configuration Wizard"]
wp_id: 4785
orig_link: "http://openmicrolab.com/nrf52-segger-embedded-studio-%ec%84%a4%ec%a0%95-cmsis-configuration-wizard/"
missing_images: 0
---

노르딕에서 제공하는 예제코드의 경우 SDK 설정이 sdk\_config.h에서 이루어 진다. 문제는 이 파일의 사이즈가 크고 #ifdef 등으로 설정이 되어 있어서 파일 자체를 보기가 불편하다. 그래서 이 설정을 쉽게 하는 툴이 제공이 되는데, 기본 SES 설정에는 없어서 따로 설정을 해야 한다.

1. Go to <strong>File -\> Open Studio Folder… -\> External Tools Configuration</strong>.
2. The tools.xml file will be opened in the editor.

다음의 코드를 삽입한다

\<item name=“Tool.CMSIS\_Config\_Wizard” wait=“no”\>

\<menu\>&amp;CMSIS Configuration Wizard\</menu\>

\<text\>CMSIS Configuration Wizard\</text\>

\<tip\>Open a configuration file in CMSIS Configuration Wizard\</tip\>

\<key\>Ctrl+Y\</key\>

\<match\>\*config\*.h\</match\>

\<message\>CMSIS Config\</message\>

\<commands\>

java -jar &quot;$(CMSIS\_CONFIG\_TOOL)&quot; &quot;$(InputPath)&quot;

\</commands\>

\</item\>

참고 – [https://infocenter.nordicsemi.com/index.jsp?topic=%2Fcom.nordic.infocenter.sdk5.v15.0.0%2Fsdk\_config.html](https://infocenter.nordicsemi.com/index.jsp?topic=%2Fcom.nordic.infocenter.sdk5.v15.0.0%2Fsdk_config.html)
