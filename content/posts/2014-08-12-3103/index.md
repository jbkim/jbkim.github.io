---
title: "이클립스(Eclipse)에서 아두이노(Arduino)사용하기"
date: 2014-08-12T03:08:15Z
lastmod: 2014-08-12T03:08:15Z
slug: "3103"
categories: ["Arduino", "Open Source Hardware", "Development", "Tool"]
tags: ["Arduino", "아두이노", "이클립스", "Eclipse", "아두이노 이클립스", "Arduino Eclipse plugin"]
wp_id: 3103
orig_link: "http://openmicrolab.com/%ec%9d%b4%ed%81%b4%eb%a6%bd%ec%8a%a4eclipse%ec%97%90%ec%84%9c-%ec%95%84%eb%91%90%ec%9d%b4%eb%85%b8arduino%ec%82%ac%ec%9a%a9%ed%95%98%ea%b8%b0/"
missing_images: 1
---

### 이클립스 개발환경에서 아두이노사용하기

1. 이클립스(Eclipse) 설치 [http://www.eclipse.org/downloads/](http://www.eclipse.org/downloads/) <strong>Eclipse IDE for C/C++ Developers</strong> 를 설치
2. 아두이노 이클립스 플러그인: [저작자의 홈페이지](http://www.baeyens.it/eclipse/) – [Installation advice](http://www.baeyens.it/eclipse/installAdvice.shtml), 가 있으니 참고. 플러그인 설치는 이클립스를 실행후 <strong>Help \>\> Install New Software…</strong>를 실행후 “<strong>http://www.baeyens.it/eclipse/update</strong>” 주소를 입력하고 Add 버튼을 누른다. 그러면 <strong>Arduino Eclipse extensions</strong> 이 나타나는데 이것을 선택하면 설치가 된다.
3. <strong>Preferences \> General \> Workspace</strong>를 선택하고 <strong>“Save automatically before build”</strong>를 선택 ![](eclipse_arduino1.png)
4. <strong>Arduino</strong>항목에서 <strong>Arduino가 설치된 path와 library path</strong> 를 입력하고, <strong>Use Arduino ODE tools in eclipse</strong>를 선택한다. 그리고 test serial dll를 클릭해서 serial drive가 동작하는 지 확인한다.<em>(원본 이미지 유실)</em>
5. 아두이노 프로젝트 만들기: <strong>New \>\> Project \>\> Arduino \>\> New Arduino sketch</strong>를 선택, 프로젝트 이름를 설정, 보드와 COM port를 설정하면 setup()과 loop()함수가 만들어진 빈 프로젝트가 생긴다.
6. 간단한 blink 예제를 만들고 <strong>Project \>\> Build All</strong>하면 컴파일이되고, <strong>AVR \>\> Upload Project to Target Devic</strong>e를 선택하면 아두이노 보드에 프로그래밍이된다.![](Arduino_Eclipse_Test.png)
