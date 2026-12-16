---
title: "제목을 여기에"
date: {{ .Date }}
slug: "{{ substr (path.Base (path.Dir .File.Path)) 11 }}"
draft: true
categories: []
tags: []
---

본문을 Markdown으로 씀. 이미지는 이 폴더에 넣고 `![설명](파일명.jpg)` 로 붙임.
