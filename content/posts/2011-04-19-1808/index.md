---
title: "Spinneret Web Server 보드 사용기"
date: 2011-04-19T11:25:11Z
lastmod: 2011-04-19T11:25:11Z
slug: "1808"
categories: ["Open Source Hardware"]
tags: ["WIZNET", "parallax", "Propeller", "spinneret web server"]
wp_id: 1808
orig_link: "http://openmicrolab.com/spinneret-web-server-%eb%b3%b4%eb%93%9c-%ec%82%ac%ec%9a%a9%ea%b8%b0/"
missing_images: 6
---

Spinneret의 뜻은 (동물) (거미·누에 등의) 방적 돌기 ((실이 나오는 구멍))… 보드에 뒷면에 거미와 거미줄 그림이 있다….

<em>(원본 이미지 유실)</em>

이 보드는 Parallax([www.parallax.com](http://www.parallax.com/))사의 Propeller칩과 Wiznet([www.wiznet.co.kr](http://www.wiznet.co.kr/))의 W5100이 내장된 웹서버 보드이다.
웹서버 어플리케이션을 위해 mSD카드도 장착이 되어 있다.
Open Source Hardware 플랫폼을 지향하기 때문에 모든 자료들은 웹상에 오픈이 되어 있다.
하지만 Propellar칩은 코아가 8개가 들어간 병렬칩으로 좀 생소하기 때문에 익숙해 지기까지는 좀 시간이 걸릴 것 같다.
각 코아는 Cog라고 불린다. 아래 그림 참고..

<em>(원본 이미지 유실)</em>

일단 필요한 것은 개발툴 및 메뉴얼을 [http://www.parallax.com/tabid/832/Default.aspx](http://www.parallax.com/tabid/832/Default.aspx) 에서 다운받아서 설치를 하는데, 컴파일러 <strong>Propeller/Spin Tool Software v1.2.7 (R2)</strong> 를 다운 받아서 설치를 하면 serial terminal 및 메뉴얼까지 설치가 된다.

<em>(원본 이미지 유실)</em>

Spinneret Web Server 보드 관련 자료는
[http://www.parallax.com/Store/Microcontrollers/PropellerDevelopmentBoards/tabid/514/ProductID/710/List/0/Default.aspx?SortField=ProductName,ProductName](http://www.parallax.com/Store/Microcontrollers/PropellerDevelopmentBoards/tabid/514/ProductID/710/List/0/Default.aspx?SortField=ProductName,ProductName) 에서 다운로드하면 된다.

<strong>Spinneret Web Server Docs (.pdf)</strong>

cfile8.uf.134EAE4F4DAD6D0026BE33.pdf

<strong>Spinneret Schematic (.pdf)</strong>

cfile8.uf.1647D44F4DAD6D183786D9.pdf

<strong>WIZnet W5100 SPI Driver (OBEX)</strong> [http://obex.parallax.com/objects/614/](http://obex.parallax.com/objects/614/) 에서 다운로드

<em>(원본 이미지 유실)</em>

<strong>Prop Plug : FTDI의 USB to Serial 칩이 내장된 모듈 보드</strong>

전원을 J6의 2,3번에 5V를 입력하면 보드가 동작을 하고, 설치된 컴파일러에서 바이너리를 J2에 연결된 Prop plug를 통해 다운로드하면 된다.

<em>(원본 이미지 유실)</em>

동작하는 시리얼 터미널 프로그램.

<em>(원본 이미지 유실)</em>
