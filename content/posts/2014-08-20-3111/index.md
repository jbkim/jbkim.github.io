---
title: "맥용 wxPython 설치시 에러"
date: 2014-08-20T01:46:43Z
lastmod: 2014-08-20T01:46:43Z
slug: "3111"
categories: ["Development", "Tool"]
tags: ["Mac", "맥 개발툴", "wxPython"]
wp_id: 3111
orig_link: "http://openmicrolab.com/%eb%a7%a5%ec%9a%a9-wxpython-%ec%84%a4%ec%b9%98%ec%8b%9c-%ec%97%90%eb%9f%ac/"
missing_images: 0
---

wxPython은 다음 링크에서 다운로드를 받는다. [http://www.wxpython.org/download.php](http://www.wxpython.org/download.php)

맥용 패키지를 다운로드 받으면 다음과 같은 에러메세지가 뜨는데, 이것은 패키지가 사인이 안돼있어서 (old-style package) 그렇다.

![](package_error2.png)

해결 방안은 <strong>“시스템 환경설정 \>\> 보안 및 개인 정보 \>\> 일반”</strong>에서 <strong>모든 곳에서 다운로드한 App 허용을 선택</strong>하면 된다.
