---
title: "Sublime Text 2 프린팅하기"
date: 2014-03-21T10:06:44Z
lastmod: 2016-09-21T01:36:47Z
slug: "2943"
categories: ["Development", "Tool"]
tags: ["Sublime Text 2"]
wp_id: 2943
orig_link: "http://openmicrolab.com/sublime-text-2-%ed%94%84%eb%a6%b0%ed%8c%85%ed%95%98%ea%b8%b0/"
missing_images: 0
---

Sublime Text 2에는 프린팅 기능이 없다. 플러그인을 설치를 해야하는데…

“Simple Print Function”를 인스톨한다.

> Tool \> Command Palette \> Install Package에서 “Simple Print Function”를 찾아서 인스톨한다.

이게 제대로 동작을 하려면 “enscript”가 필요하므로 brew를 사용하여 인스톨한다.

> brew install enscript

원래 소스 코드가 아닌 txt 파일을 인쇄하려고 했었는데, 프린트를 하면 한글은 깨짐. -\_-;;;

참고로 Homebrew설치는 터미널에서 다음을 실행한다.

`/usr/bin/ruby -e "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/master/install)"`
