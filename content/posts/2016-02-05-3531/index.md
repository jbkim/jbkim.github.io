---
title: "아두이노 스케치를 네트워크로 업로드하기 – Arduino update remotely"
date: 2016-02-05T07:47:54Z
lastmod: 2016-09-02T14:15:55Z
slug: "3531"
categories: ["Arduino", "Open Source Hardware", "Wiznet"]
tags: ["네트워크", "Arduino", "아두이노", "remote", "firmware", "update"]
wp_id: 3531
orig_link: "http://openmicrolab.com/%ec%95%84%eb%91%90%ec%9d%b4%eb%85%b8-%ec%8a%a4%ec%bc%80%ec%b9%98%eb%a5%bc-%eb%84%a4%ed%8a%b8%ec%9b%8c%ed%81%ac%eb%a1%9c-%ec%97%85%eb%a1%9c%eb%93%9c%ed%95%98%ea%b8%b0-arduino-remote-firmware-update/"
missing_images: 0
---

아두이노 보드의 펌웨어는 USB 케이블을 PC와 연결후 PC상에서 잡히는 것은 COM 포트를 통해 아두이노 IDE를 통해 업데이트가 된다. 좀 더 구체적으로는 [avrdude](http://www.nongnu.org/avrdude/)라는 프로그램을 써서 [stk500프로토콜](http://www.atmel.com/images/doc2591.pdf)을 사용해서 프로그램이 된다.

### 아두이노 스케치를 네트워크로 업로드하기

<strong>필요한 것들</strong>

- [Wiznet의 WIZ550S2E](http://www.wiznet.co.kr/product-item/wiz550s2e/) – 1개
- Arduino pro mini – 테스트에 사용한 아두이노 보드
- 와이어링 케이블 – WIZ550S2E와 Arduino pro mini를 연결
- TFTP server program – Windows의 경우 [tftpd](http://tftpd32.jounin.net/tftpd32_download.html), 맥의 경우 [Tftp Server](http://ww2.unime.it/flr/tftpserver/)
- 아두이노 IDE 프로그램

#### 케이블 연결 및 설정

WIZ550S2E는 Serial to Ethernet 게이트웨이 모듈로 시리얼로 들어온 데이터는 네트워크로 보내고, 네트워크에서 들어온 데이터는 시리얼로 보낸다. [WIZ550S2E의 회로도](http://wizwiki.net/wiki/doku.php?id=products:wiz550s2e:wiz550s2eds_kr)를 보면 J1에 있는 입력핀들은 풀업이 되어 있어서, 아두이노와 연결에 필요한 핀은 3V3D, GND, TXD, RXD, STATUS2 핀이다.

![wiz550s2e\_pin](wiz550s2e_pin-300x253.jpg)

TXD, RXD는 아두이노의 RXD, TXD에 연결을 하고 STATUS2를 아두이노의 DTR에 연결을 한다. 이 DTR 신호는 아두이노 보드의 리셋에 연결이 되어 있다. 따라서 아두이노 IDE에서 스케치 업로드를 하면 연결된 보드의 DTR을 트리거링해서 아두이노 보드를 리셋시키고, 아두이노는 bootloader로 진입한다. 그리고 이 bootloader에서는 일정 시간안에 stk500 프로토콜에 해당되는 메시지가 들어오면 펌웨어를 업데이트하고, 그렇지 않으면 0번지에 위치한 프로그램으로 jump한다. 이 DTR을 트리거링 하는 것은 WIZ550S2E 펌웨어를 수정해서 적용을 할 것이다.

<strong>모듈의 설정</strong>

모듈의 설정은 Configtool을 사용해서 설정을 하며, 아래 그림을 참고한다. 특별한 것은 없고 IP, Port, Working mode 정도만 설정하면 되고, <strong>주의 할 것은 baud rate인데 Arduino pro mini의 경우는 57600</strong>이다. 각 보드를 프로그래밍하는 baudrate는 맥의 경우 Arduino.app/Contents/Java/hardware/arduino/avr/boards.txt파일에 정의가 되어 있다.

![configtool](configtool.png)

#### WIZ550S2E 펌웨어 수정하기

WIZ550S2E 모듈의 하드웨어 자료와 펌웨어 소스, Configtool의 코드까지 모든 소스는 [위키](http://wizwiki.net/wiki/doku.php?id=products:wiz550s2e:wiz550s2e_download)에 있다. Configtool은 모듈설정에 필요하니 다운로드를 해서 설치를 하고, 수정할 펌웨어는[github](https://github.com/Wiznet/WIZ550S2E)에서 다운로드를 한다. 그리고 소스를 컴파일할 컴파일러는 NXP의 [LPCXPresso](https://www.lpcware.com/lpcxpresso)는 회원가입 후 다운로드해서 설치를 한다. 참고로 위키에는 LPCXpresso v7.5.0\_254에 최적화되어 있다고 하는데 최근 버전인 8.0도 전혀 문제가 없다. github에서 다운로드한 zip파일을 LPCXpresso에서 import해서 WIZ550S2E\_APP의 S2E.c를 수정하는데, 수정한 코드는 단 한줄로 TCP 연결이 이루어졌을때 LED를 켜는 부분을 켰다가 끄는 형태로 수정을 한다. 그럼 STATUS2의 핀이 Low에서 High로 되어 DTR를 토글시켜 아두이노가 리셋이 된다.

![lpcecpress](lpcecpress-1024x761.png)

#### 수정된 펌웨어 업로드하기

펌웨어 업데이트는 TFTP를 사용하므로 설치한 TFTP 서버에서 bin파일을 모듈이 수신 할 수 있도록 설정을 한다. Confitool로 search를 해서 업에디트 할 모듈을 찾은 후 F/W Uploading 버튼을 누르고, 서버 IP를 PC의 IP주소, Port를 69, File Name을 WIZ550S2E\_App.bin로 하고 OK 버튼을 누르면 모듈은 재부팅 후 TFTP로 펌웨어를 업데이트 한다. 참고로 펌웨어를 수정하면서 기존 펌웨어와 구별을 하기 위해 common.h에서 모듈의 펌웨어를 9.0.0으로 바꾸었다. 한줄 수정된 펌웨어의 코드는 [github](https://github.com/jbkim/WIZ550S2E/releases/tag/v9.0.0)에서… 바이너리는 [dropbox](https://www.dropbox.com/s/yr1fcah08uj8ujg/WIZ550S2E_App.bin?dl=0)에서 다운로드.

<strong>Avrdude 설정 변경</strong>스케치를 업로드 할때는 연결된 시리얼로 데이터는 전송하는데, avrdude의 설정을 강제로 변경을 해서 아두이노 IDE가 서버의 IP:Port로 접속을 하게한다.

맥의 경우 아두이노가 설치된 폴더/Contents/Java/hardware/arduino/avr/platform.txt에 있는 내용중

> tools.avrdude.upload.pattern=”{cmd.path}” “-C{config.path}” {upload.verbose} -p{build.mcu} -c{upload.protocol} -P{serial.port} -b{upload.speed} -D “-Uflash:w:{build.path}/{build.project\_name}.hex:i”

<strong>-P{serial.port}를 -P net:host:port</strong>로 변경한다. 즉 host:port를 모듈의 IP와 port로 수정한다.

<strong>동작테스트</strong>

아래그림과 같이 연결을 하고 전원을 연결한다. 그리고 아두이노 IDE에서 스케치를 업로드를 하면 컴파일이 되고 avrdude는 모듈의 IP로 접속을 해서 아두이노를 프로그래밍한다. 간단하게 blink예제를 타이밍을 바꿔서 테스트를 해봤는데 잘된다. 나중에 시간이 되면 Avrdude 설정을 바꾸지 않고, Arduino IDE에서 IP:Port를 입력할 수 있게 코드를 수정해서 빌드하면 좋을 듯~~

![wiz550s2e\_arduino](wiz550s2e_arduino-1024x768.jpg)

업데이트 – Mac에서 작업을 해서 Windows에서도 될 줄 알았는데, avrdude 코드를 보니 다음과 같이 win32에서는 network을 지원을 하지 않는다. 즉 net:\<host\>:\<port\> 형태는 바로 “ser\_open(): network connects are currently not implemented for Win32 environments” 라는 메시지를 뿌리고 리턴한다.

> /\*
> \* If the port is of the form “net:\<host\>:\<port\>”, then
> \* handle it as a TCP connection to a terminal server.
> \*
> \* This is curently not implemented for Win32.
> \*/
> if (strncmp(port, “net:”, strlen(“net:”)) == 0) {
> fprintf(stderr,
> “%s: ser\_open(): network connects are currently not”
> “implemented for Win32 environments\\n”,
> progname);
> return -1;
> }
