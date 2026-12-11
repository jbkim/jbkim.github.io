---
title: "맥 OS에서 AVR 툴 체인 설치"
date: 2016-09-13T06:56:05Z
lastmod: 2019-01-12T07:39:41Z
slug: "3753"
categories: ["Infomation", "Development", "Tool"]
tags: ["맥", "Avr", "avrdude", "맥 OS", "mac os"]
wp_id: 3753
orig_link: "http://openmicrolab.com/%eb%a7%a5-os%ec%97%90%ec%84%9c-avr-%ed%88%b4-%ec%b2%b4%ec%9d%b8-%ec%84%a4%ec%b9%98/"
missing_images: 0
---

ruby -e “$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/master/install)”
brew tap osx-cross/avr
brew install avr-gcc
brew install avrdude –with-usb

참고

– [https://github.com/osx-cross/homebrew-avr](https://github.com/osx-cross/homebrew-avr)

– [http://maxembedded.com/2015/06/setting-up-avr-gcc-toolchain-on-linux-and-mac-os-x/](http://maxembedded.com/2015/06/setting-up-avr-gcc-toolchain-on-linux-and-mac-os-x/)
