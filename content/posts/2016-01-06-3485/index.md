---
title: "OS X 10.11 엘캐피탄에서 FTDI 인식 문제"
date: 2016-01-05T23:52:59Z
lastmod: 2016-01-05T23:52:59Z
slug: "3485"
categories: ["Infomation", "Development"]
tags: ["OS X 10.11", "엘캐피탄", "FTDI"]
wp_id: 3485
orig_link: "http://openmicrolab.com/os-x-10-11-%ec%97%98%ec%ba%90%ed%94%bc%ed%83%84%ec%97%90%ec%84%9c-ftdi-%ec%9d%b8%ec%8b%9d-%eb%ac%b8%ec%a0%9c/"
missing_images: 0
---

엘캐피탄에서 FTDI 인식이 불안해서 루트리스(Rootless) 기능을 강제로 해체하는 것을 시도한다.
참고로 루트리스는 사용자나 응용프로그램이 시스템 파일을 삭제하거나 변조할 수 없도록 “커널 레벨”에서 파일을 잠그는 강력한 보안 기능이다.
<strong>루트리스(Rootless) 강제로 해체하기</strong>

> 전원을 끄고, Command + R을 누르면서 전원을 켠다.
> 터미널에서 csrutil disable를 입력후 reboot
> csrutil status에서 disable 된 것을 확인할 수 있다.

다시 enable하려면 csrutil enable
