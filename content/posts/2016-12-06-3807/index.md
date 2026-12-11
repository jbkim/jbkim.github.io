---
title: "Mac OS X 커맨드라인에서 Gatekeeper 기능 설정"
date: 2016-12-06T01:46:44Z
lastmod: 2016-12-06T01:46:44Z
slug: "3807"
categories: ["Infomation", "Development"]
tags: ["Mac OS X", "Gatekeeper"]
wp_id: 3807
orig_link: "http://openmicrolab.com/mac-os-x-%ec%bb%a4%eb%a7%a8%eb%93%9c%eb%9d%bc%ec%9d%b8%ec%97%90%ec%84%9c-gatekeeper-%ea%b8%b0%eb%8a%a5-%ec%84%a4%ec%a0%95/"
missing_images: 0
---

애플 앱 스토어가 아닌 다른 경로로 프로그램을 다운로드해서 인스톨시 문제가 생기는 경우, 대부분의 경우 원인은 Gatekeeper가 enable되어서 생기는 문제.

현재 상태확인

> spctl –status

비활성화 & 활성화

> sudo spctl –master-disable
>
> sudo spctl –master-enable
