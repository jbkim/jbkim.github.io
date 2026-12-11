---
title: "파이썬을 사용한 실시간 데이터 그래프"
date: 2021-07-20T09:51:10Z
lastmod: 2021-07-22T03:24:41Z
slug: "4752"
categories: ["Python", "Development"]
tags: ["Arduino", "Python"]
wp_id: 4752
orig_link: "http://openmicrolab.com/4752-2/"
missing_images: 0
---

아두이노에도 데이터를 실시간으로 plot하는 기능이 있지만, 오토스케일링 기능 때문에 가끔 불편할 때도 있다. Python Playground 책의 저자의 블로그를 보니 실시간으로 시리얼 데이터를 받아서 mathplot을 사용해서 그래프를 출력하는 프로그램이 있어서 사용해 봤다.

<script src="https://gist.github.com/jbkim/eb95331f18336ffdc5b5992ad60c158d.js"></script>

> 사용법: python ldr.py –port \[port\]

VS Code에서 파이썬 코드를 디버깅할 때 인자를 입력 빋아서 디버깅하는 방법이 있는 것 같아서 구글링을 해보고 tasks.json파일을 수정해서 해봤는데, 잘 안되어서 코드를 수정해서 테스트를 했다. 원래 사용법은 위 사용법처럼 포트명을 입력을 해야 함.

[![](ldr-300x255.png)](ldr.png)
