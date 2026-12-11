---
title: "팁 – 윈도우즈 커맨드 프롬프트에서 프로세서 끝내기"
date: 2014-08-22T06:20:46Z
lastmod: 2014-08-22T06:20:46Z
slug: "3129"
categories: ["Tip"]
tags: []
wp_id: 3129
orig_link: "http://openmicrolab.com/%ed%8c%81-%ec%9c%88%eb%8f%84%ec%9a%b0%ec%a6%88-%ec%bb%a4%eb%a7%a8%eb%93%9c-%ed%94%84%eb%a1%ac%ed%94%84%ed%8a%b8%ec%97%90%ec%84%9c-%ed%94%84%eb%a1%9c%ec%84%b8%ec%84%9c-%eb%81%9d%eb%82%b4%ea%b8%b0/"
missing_images: 0
---

윈도우즈 작업 관리자에서 프로세스를 찾은 후 클릭해서 프로세스를 끝낼 수도 있지만, 프로세스 이름을 알고 있다면 그리고 여러개를 한꺼번에 끝내려면 윈도우즈 커맨드 프롬프트에서 작업을 해야한다.

이때 필요한 명령어는 <strong>tasklist, taskkill</strong>

만약 프로세스 이름이 vmware로 시작하는 프로세서이면 /FI 옵션으로 필터를 건다.

> tasklist /FI “IMAGENAME eq vmware\*”
>
> taskkill /F /FI “IMAGENAME eq vmware\*”
