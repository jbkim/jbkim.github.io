---
title: "LeafLabs의 Maple mini, Maple Ret 5 보드 사용기"
date: 2011-11-25T11:31:38Z
lastmod: 2011-11-25T11:31:38Z
slug: "2173"
categories: ["Open Source Hardware"]
tags: ["Arduino", "오픈소스 하드웨어", "open hardware", "Leaflabs", "maple"]
wp_id: 2173
orig_link: "http://openmicrolab.com/leaflabs%ec%9d%98-maple-mini-maple-ret-5-%eb%b3%b4%eb%93%9c-%ec%82%ac%ec%9a%a9%ea%b8%b0/"
missing_images: 3
---

[Arduino](http://arduino.cc/)가 AVR을 기반으로 하여 오픈하드웨어 플랫폼을 주도하고 있는데, [Leaflabs](http://leaflabs.com/)은 STM32시리즈를 기반으로 하는 오픈하드웨어 플랫폼을 만들고 있다. [Leaflabs](http://leaflabs.com/)의 보드들의 이름은 Maple이다.
[Leaflabs](http://leaflabs.com/)사의 홈페이지에서 주문을 하니 한 일주일만에 배송이 되었다. [Arduino](http://arduino.cc/)가 요즘에는 브랜딩 작업을 하고 있고, 포장 및 디자인까지 신경을 쓰는 반면 역시 후발 주자답게 포장이 좀 허접하다. 대신 사탕을 같이 넣어서 주네..ㅋㅋ

<em>(원본 이미지 유실)</em>

<em>(원본 이미지 유실)</em>

아두이노와 같은 모습의 IDE를 사용하는데, 일단 처음 부터 막힌다. [IDE 다운로드](http://static.leaflabs.com/pub/leaflabs/maple-ide/maple-ide-0.0.12-windowsxp32.zip)

<em>(원본 이미지 유실)</em>

몇시간의 삽질끝과 [bootloader](http://leaflabs.com/docs/bootloader.html) 소스까지 받아서 bootloader 가 어떻게 동작을 하는지 알아낸 후에야 이해가 된다.
Windows 환경의 경우 드라이버를 수동으로 설치를 해야 하는데 2 종류의 드라이버를 설치를 해야한다.
-. Maple R3 COM port 드라이버
-. LibUSB-Win32 Devices 드라이버
만약 위 2번째 드라이버가 설치가 안되어 있으면, 다운로드시

<strong>Couldn’t find the DFU device: \[1EAF:0003\]</strong>

라는 메시지가 뜬다.

설치를 하는 방법이 좀 까다로운데, 리셋을 누르면 LED가 6번 빨리 깜박인다.
이 다음에 BUT 버튼을 누른후 장지관리자에서 설치가 되지 않은 드라이버를 수동으로 설치를 한다.
즉 Perpetual bootloader mode에서 설치를 해야 한다.
설치 파일은 IDE를 인스톨한 폴더 아래 drivers\\mapleDrv 아래 dfu, serial 폴더에 각각 있다.

LeafLabs에 있는 Andrew가 알려준 유튜브에 있는 동영상

<iframe src="https://www.youtube.com/embed/rvNIeKuXsxM?rel=0&amp;wmode=transparent" width="420" height="315" frameborder="0" allowfullscreen loading="lazy"></iframe>

[http://leaflabs.com/docs/maple-ide-install.html#id4](http://leaflabs.com/docs/maple-ide-install.html#id4) 에 있는 설치 정보.

First, install DFU drivers (for uploading code to your Maple) using the following steps.

1. Plug your Maple into the USB port.
2. Hit the reset button on your Maple (it’s the small button at the bottom left, labeled RESET). Notice that it blinks quickly 6 times, then blinks slowly a few more times.
3. Hit reset again, and this time push and hold the other button during the 6 fast blinks (the button is on the top right; it is labeled BUT). You can release it once the slow blinks start.
4. Your Maple is now in [<em>perpetual bootloader mode</em>](http://leaflabs.com/docs/troubleshooting.html#troubleshooting-perpetual-bootloader). This should give you a chance to install the DFU drivers.
5. Windows should now prompt you for some drivers. In the top level directory of the Maple IDE, point Windows to drivers/mapleDrv/dfu/.

Next, install serial drivers (for communicating with your Maple using serial over USB).

1. Reset your Maple and allow it to exit the bootloader (wait for the slow blinking to stop). The Maple will next start running whatever program was uploaded to it last. (New Maples will start running the test program we upload to them before shipping them to you).
2. Once Maple is running some user code, Windows should prompt you for more drivers. Point windows to driver/mapleDrv/serial.

일단 각각의 드라이버가 설치가 잘 되면 그 다음은 Arduino에서 작업을 하듯 할 수 있다.
