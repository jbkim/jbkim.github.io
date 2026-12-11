---
title: "MAC OS에 Homebrew 설치하기"
date: 2014-03-21T09:51:08Z
lastmod: 2015-01-28T15:07:45Z
slug: "2940"
categories: ["Development", "Tool"]
tags: ["Mac OS X", "Homebrew"]
wp_id: 2940
orig_link: "http://openmicrolab.com/mac-os%ec%97%90-homebrew-%ec%84%a4%ec%b9%98%ed%95%98%ea%b8%b0/"
missing_images: 0
---

OS X용 패키지 관리자인 Homebrew 설치하기
영문 사이트: [http://brew.sh/](http://brew.sh/)
한글 사이트: [http://brew.sh/index\_ko.html](http://brew.sh/index_ko.html)

설치는 간단하다. 터미널에서 다음을 실행한다.

<del>`ruby -e "$(curl -fsSL https://raw.github.com/Homebrew/homebrew/go/install)"`</del>
위치가 바뀌어서 다음과 같이 입력을 해야 한다.
`ruby -e "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/master/install)"`
다만 설치를 위해서는 Xcode용 Command Line Tools가 설치되어 있어야 한다.

### 주요 명령어

- brew install formula // 패키지 설치
- brew remove formula // 패키지 삭제
- brew info formula // 패키지 정보
- brew upgrade \[formula\] // 설치한 패키지의 최신버전을 설치
- brew list 또는 brew ls // 설치한 formula 목록
- brew update // Homebrew 업데이트
- brew doctor // 시스템에 문제가 있는지 확인
- brew outdated // 내가 설치한 formula 목록의 이후 버전이 나왔는지 확인
- brew cleanup // fomula 의 모든 과거버전을 제거함
