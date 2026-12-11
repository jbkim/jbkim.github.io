---
title: "윈도우 환경에서의 오픈소스 프로그래밍 툴 설치"
date: 2014-08-22T04:02:24Z
lastmod: 2014-09-22T08:19:40Z
slug: "3126"
categories: ["Infomation", "Development", "Tool"]
tags: ["Git", "오픈소스 프로그래밍", "MinGw", "NSIS"]
wp_id: 3126
orig_link: "http://openmicrolab.com/%ec%9c%88%eb%8f%84%ec%9a%b0-%ed%99%98%ea%b2%bd%ec%97%90%ec%84%9c%ec%9d%98-%ec%98%a4%ed%94%88%ec%86%8c%ec%8a%a4-%ed%94%84%eb%a1%9c%ea%b7%b8%eb%9e%98%eb%b0%8d-%ed%88%b4-%ec%84%a4%ec%b9%98/"
missing_images: 0
---

원래 맥(Mac)을 사용하기 때문에 윈도우즈는 은행업무를 할때나 HWP 파일을 작성할때 빼고는 사용하지 않는다. 그런데 배포할 프로그램이 3가지 OS (Mac, Linux, Win)인지라 윈도우 환경에서도 개발툴의 설치가 필요하다. 사실 코드의 수정 보다도 이런 작업이 더 어려울 수 있는데, [software deployment](https://en.wikipedia.org/wiki/Software_deployment)(한글로는 뭔지 잘….)를 위해서는 필요한 작업이고……..

내용은 윈도우환경에서 리눅스 개발환경 설치하기 정도가 될 것 같다. 리눅스 버젼의 배포판을 위해 가상머신에 우분투도 설치해서 설치패키지를 만들어 봤는데, 생각보다 깔끔하고 문제 없이 동작한다. 개발용이 아닌 한글을 사용한 워드, PPT작업등의 일반 업무 사용을 위해서는 어떨지 살짝 궁금하기도 했다는…

일단 필요한 프로그램은 컴파일을 위한 MinGW, 코드를 github에서 받고 bash 환경을 위한 프로그램, 마지막으로 윈도우즈 설치프로그램을 만들어 주는 프로그램이 필요하다.

### MinGW

- Minimalist GNU for Windows이라 불리우는 s/w 패키지이다. [http://www.mingw.org/](http://www.mingw.org/) 에서 Downloads 항목의 Installer에 있는 mingw-get-setup.exe 파일을 받아서 설치를 한다. 구글링을 해보니 mingw 5.1.4나 mingw5.16에 대한 소개가 있는데 g++버젼이 오래되어서 컴파일이 안될 수 있다.
- ![](MinGW.png)
- 프로그램을 설치 한 후 필요한 컴파일러를 선택을 하면 다운로드 및 설치가 자동으로 된다.

### Git-bash

- [http://git-scm.com/downloads](http://git-scm.com/downloads) 윈도우 버젼을 받아서 설치한다. 설치후 git-bash 를 사용하여 코드를 받고 패키지 컴파일을 위한 스크립트를 실행할 것이다.

### NSIS

- nullsoft scriptable install system
- 상용프로그램으로 인스톨쉴드같은 것을 썼는데, 오픈소스인 NSIS도 같은 기능을 한다.
- 오래된 프로그램이라 구글링하면 한글로 정리된 구체적인 사용법들이 많다.
