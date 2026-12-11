---
title: "맥에서 avrdude 설치하기"
date: 2018-05-25T01:34:41Z
lastmod: 2018-05-25T01:34:41Z
slug: "4307"
categories: ["Development", "Tip"]
tags: ["Mac", "Avr", "avrdude"]
wp_id: 4307
orig_link: "http://openmicrolab.com/%eb%a7%a5%ec%97%90%ec%84%9c-avrdude-%ec%84%a4%ec%b9%98%ed%95%98%ea%b8%b0/"
missing_images: 0
---

맥에서 AVR 개발 환경을 셋업하는 방법은 [AVR SetupStep-by-step how to install AVR dev tools](http://www.ladyada.net/learn/avr/setup-mac.html)에 잘 정리가 되어있다. 기본적으로 Arduino IDE를 설치하면 컴파일러나 make까지 설치가 되는데, [Marlin](http://marlinfw.org/) 코드를 컴파일해서 다운로드 할 경우 make파일에 avrdude의 경로 설정이 없어서 이 경로를 .bash\_profile에 설정을 하거나 avrdude를 홈 디렉토리에 설정을 하면된다.

### avrdude 설치하기

- 다운로드 [http://download.savannah.gnu.org/releases/avrdude/](http://download.savannah.gnu.org/releases/avrdude/)
- 홈 디렉토리에 압축을 푼다.
- 터미널에서 다음과 같이 설정, 컴파일, 인스톨.

> <strong>cd avrdude-6.3</strong>
> <strong>./configure</strong>
> <strong>make</strong>
> <strong>sudo make install</strong>
