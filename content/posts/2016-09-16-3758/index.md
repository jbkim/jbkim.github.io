---
title: "BBC Microbit 오프라인에서 사용하기"
date: 2016-09-16T09:43:18Z
lastmod: 2016-12-06T01:50:04Z
slug: "3758"
categories: ["ARM", "mbed", "Microbit", "Development", "Tool"]
tags: ["mbed", "microbit", "오프라인", "offline"]
wp_id: 3758
orig_link: "http://openmicrolab.com/bbc-microbit-%ec%98%a4%ed%94%84%eb%9d%bc%ec%9d%b8%ec%97%90%ec%84%9c-%ec%82%ac%ec%9a%a9%ed%95%98%ea%b8%b0/"
missing_images: 0
---

BBC microbit를 오프라인에서 사용하려면 [링크](http://yottadocs.mbed.com/#installing)를 참고 하고 Manuall Installation 항목을 따라서 환경을 셋업한다.

<strong>1. yotta설치</strong>

Mac OS의 경우

> brew tap ARMmbed/homebrew-formulae
> brew install python cmake ninja arm-none-eabi-gcc
> pip install yotta

<strong>Trouble shooting</strong>
brew 관련 아래과 같은 문제가 있을 경우

<script src="https://gist.github.com/jbkim/10f80f630c0ba820472bf5408f8dd8d0.js"></script>

> sudo chown -R $(whoami):admin /usr/local
> cd $(brew –prefix) && git fetch origin && git reset –hard origin/master

<strong>터미널에서 다음과 같은 에러메시지가 나올때</strong>
error: connection error: (“bad handshake: Error(\[(‘SSL routines’, ‘ssl3\_get\_server\_certificate’, ‘certificate verify failed’)\],)”,)

> pip install -U certifi

참고: [https://github.com/ARMmbed/yotta/issues/744](https://github.com/ARMmbed/yotta/issues/744)

<strong>2. Srecord 설치</strong>

> brew install srecord

<strong>3. 예제 코드 받기</strong>

> git clone https://github.com/lancaster-university/microbit-samples
> cd microbit-samples

<strong>4. 타겟을 miccrobit로 설정</strong>

> yt target bbc-microbit-classic-gcc

<strong>5. 프로젝트 빌드</strong>

> yt build

<strong>6. 마이크로비트에 다운로드 하기</strong>
마이크로비트는 MICROBIT라는 이름의 외장디바이스로 되어 있으니 hex파일을 copy하면 된다.

> cp ./build/bbc-microbit-classic-gcc/source/microbit-samples-combined.hex /Volumes/”MICROBIT”

<strong>참고</strong>
[https://lancaster-university.github.io/microbit-docs/offline-toolchains/](https://lancaster-university.github.io/microbit-docs/offline-toolchains/)
[http://yottadocs.mbed.com/#installing](http://yottadocs.mbed.com/#installing)
