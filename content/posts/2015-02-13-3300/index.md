---
title: "git 관련 팁 – .gitignore"
date: 2015-02-13T01:06:53Z
lastmod: 2015-02-13T01:06:53Z
slug: "3300"
categories: ["Infomation", "Development", "Tip", "Uncategorized"]
tags: ["Git", "github", ".gitignore"]
wp_id: 3300
orig_link: "http://openmicrolab.com/git-%ea%b4%80%eb%a0%a8-%ed%8c%81-gitignore/"
missing_images: 0
---

.gitignore를 설정 전에 원하지 않는 파일(예를 들면 소스가 아닌 컴파일된 obj 파일 같은..)이 repositary에 add/initilized된 경우는 cache를 지우고 tracking을 다시 설정해야 한다.
먼저 필요한 파일들을 commit한후 다음의 명령어를 실행한다.
cache 삭제

> git rm -r –cached .

다시 tracking 하도록 설정

> git add .

그 다음 commit

> git commit -m “.gitignore is now working”
