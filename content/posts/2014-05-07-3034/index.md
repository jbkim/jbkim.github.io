---
title: "Mac에서 .DS_Store 일괄 삭제 및 생성 방지하는 법"
date: 2014-05-07T02:17:10Z
lastmod: 2014-05-07T02:17:10Z
slug: "3034"
categories: ["Infomation", "Development"]
tags: ["Mac", ".DS_Store"]
wp_id: 3034
orig_link: "http://openmicrolab.com/mac%ec%97%90%ec%84%9c-ds_store-%ec%9d%bc%ea%b4%84-%ec%82%ad%ec%a0%9c-%eb%b0%8f-%ec%83%9d%ec%84%b1-%eb%b0%a9%ec%a7%80%ed%95%98%eb%8a%94-%eb%b2%95/"
missing_images: 0
---

### 일괄삭제

> sudo -s
>
> find / -type f -name .DS\_Store -print -delete

/ 부터 검색을 해서 .DS\_Store가 발견이 되면 해당위치를 프린트하고 삭제를 한다.

### 생성 방지

> defaults write com.apple.desktopservices DSDontWriteNetworkStores true
