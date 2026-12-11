---
title: "Django 개발환경 설치"
date: 2017-08-05T09:20:15Z
lastmod: 2017-08-05T09:20:15Z
slug: "4015"
categories: ["Web"]
tags: ["Python", "Pip", "Virtualenv", "Django"]
wp_id: 4015
orig_link: "http://openmicrolab.com/django-%ea%b0%9c%eb%b0%9c%ed%99%98%ea%b2%bd-%ec%84%a4%ec%b9%98/"
missing_images: 0
---

$아래와 같은 것들이 필요한데, PIP 및 Virtualenv등의 설치는 [이전 포스팅](/2014/08/3116/) 참고

- Python
- Git
- Homebrew
- Xcode Command Line Tools
- pip (Package install for python)
- pil (python imaging library)
- virtualenv : 파이썬의 버추얼 환경을 위한 프로그램

<strong>파이썬 설치</strong>

> $ brew install python –universal –framework

<strong>장고 설치</strong>

> $ pip install django

sqlite <strong>설치</strong>

> $ brew install readline sqlite gdbm

<strong>파이썬 이미지 라이브러리</strong>

> pip install PIL

<strong>버추얼 환경 만들기</strong>

> $ virtualenv \[버추얼환경 이름\] –no-site-packages

<strong>버추얼 환경 실행</strong>

> $ source \[버추얼환경 이름\]/bin/activate

<strong>버추얼 환경 빠져나오기</strong>

> $ deactivate
