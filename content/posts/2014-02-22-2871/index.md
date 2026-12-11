---
title: "맥 OS X에서 숨김파일 보기 설정"
date: 2014-02-22T06:31:21Z
lastmod: 2014-02-22T06:31:21Z
slug: "2871"
categories: ["Infomation", "Development"]
tags: ["맥 OS X", "숨김파일 보기"]
wp_id: 2871
orig_link: "http://openmicrolab.com/%eb%a7%a5-os-x%ec%97%90%ec%84%9c-%ec%88%a8%ea%b9%80%ed%8c%8c%ec%9d%bc-%eb%b3%b4%ea%b8%b0-%ec%84%a4%ec%a0%95/"
missing_images: 0
---

맥 OS X에서 숨김파일 보기 설정은 기본적으로 off이다. 숨김파일을 보려면 터미널에서 다음을 입력하고 Finder를 강제로 재시작하면 된다.

> <strong>defaults write com.apple.Finder AppleShowAllFiles YES</strong>

만약 원래 상태로 돌리려면

> <strong>defaults write com.apple.Finder AppleShowAllFiles NO</strong>
