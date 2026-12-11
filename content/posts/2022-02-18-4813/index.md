---
title: "bad interpreter: /bin/bash^M: no such file or directory"
date: 2022-02-18T06:16:11Z
lastmod: 2022-02-18T06:16:11Z
slug: "4813"
categories: ["Infomation", "Development"]
tags: ["dos2unix"]
wp_id: 4813
orig_link: "http://openmicrolab.com/bad-interpreter-bin-bashm-no-such-file-or-directory/"
missing_images: 0
---

쉘 스크립트를 실행을 했는데, “bad interpreter: /bin/bash^M: no such file or directory”이런 메시지가 나오면 dos2unix를 실행한다.

> $ brew install dos2unix
>
> $dos2unix ./build\_all.sh
>
> $./build\_all.sh
