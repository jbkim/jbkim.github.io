---
title: "아두이노 IDE  빌드 환경 만들기"
date: 2012-04-14T13:41:34Z
lastmod: 2012-04-14T13:41:34Z
slug: "2275"
categories: ["Open Source Hardware"]
tags: ["Arduino", "아두이노", "ant", "cygwin", "태그를 입력해 주세요."]
wp_id: 2275
orig_link: "http://openmicrolab.com/%ec%95%84%eb%91%90%ec%9d%b4%eb%85%b8-ide-%eb%b9%8c%eb%93%9c-%ed%99%98%ea%b2%bd-%eb%a7%8c%eb%93%a4%ea%b8%b0/"
missing_images: 2
---

[아두이노 IDE의 한글화](http://arduino.cc/playground/Main/LanguagesIDE)를 진행하기 위해 윈도우즈 환경에 아두이노 IDE 빌드 환경을 세팅을 했다.

<strong>1. 개발툴 설치</strong>

필요한 사항: Cygwin, Java JDK, ant가 필요하다.

1\) <strong>Cygwin</strong> : Cygwin 은 윈도우즈 환경에서 리눅스를 쓰기위한 툴이다. 이걸 다운로드 한다. <u>[http://](http://www.cygwin.com/setup.exe)[www.cygwin.com/setup.exe](http://www.cygwin.com/setup.exe)</u>

다운받은 파일을 실행시키고, 필요한 패키지만 선택을 해서 다운로드 받는다.

필요한 패키지는 <strong>git, make, gcc-mingw, g++, perl, unzip, zip, coreutils, gzip, tar</strong> 이다.

각각의 이름을 search해서 바이너리만 받는다.

국내 미러사이트가 없는데, 위치상으로 가까운 일본쪽 미러사이트를 선택을 하면 빨리 다운로드 받을 수 있다.

2\) <strong>ant</strong> :아파치 Ant는 자바라이브러리 및 command-line 툴인데 빌드할때 필요하다. [<u>http://ant.apache.org/bindownload.cgi</u>](http://ant.apache.org/bindownload.cgi) 에서

다운로드하고 설치를 한 다음에, <strong>apache-ant-xxx\\bin</strong> 를 PATH에 추가한다.

3\) <strong>Java JDK</strong>: 오라클 홈페이지에 가서 다운로드하고 설치한다.

[http://www.oracle.com/technetwork/java/javase/downloads/index.html](http://www.oracle.com/technetwork/java/javase/downloads/index.html)

시스템 환경 변수에 다음 그림과 같이 JAVA\_HOME를 추가하고 설치한 JDK의 위치를 설정한다.

만약 이 설정이 제대로 되지 않으면 빌드를 할때 “Unable to locate tools.jar. Expected to find it in C:\\Program Files\\Java\\jre6\\lib\\tools.jar” 이런 에러메시지가 뜬다.

<em>(원본 이미지 유실)</em>

<strong>2. Github에서 코드 가져오기</strong>

Cygwin Terminal을 열고 다음과 같이소스를 가져온다.

<strong>git clone git://github.com/arduino/Arduino.git</strong>

위와 같이하면 Cygwin의 home 폴더 (따로 HOME을 지정을 하지 않았으면)에 Arduino라는 폴더 아래에 소스를 가져올 것이다.

<strong>3. 빌드하기</strong>

Cygwin Terminal에서 Arduino/build 로 이동한후 ant 라고 치면 빌드를 한다.

<em>(원본 이미지 유실)</em>

Arduino/build/windows/work 아래에 arduino.exe 파일이 생겼을 것이다.
