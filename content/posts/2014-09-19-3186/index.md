---
title: "큐라 한글화 – Cura Korean Translation"
date: 2014-09-19T07:58:07Z
lastmod: 2014-11-17T07:19:48Z
slug: "3186"
categories: ["3D Printer"]
tags: ["Cura", "큐라", "3d Print", "큐라 한글번역"]
wp_id: 3186
orig_link: "http://openmicrolab.com/%ed%81%90%eb%9d%bc-%ed%95%9c%ea%b8%80%ed%99%94-cura-korean-translation/"
missing_images: 0
---

![](Cura_Hangul_Win.png)

네이버 카페에서 누군가 큐라(Cura)를 한글화한 것을 몇 건을 봤는데, po파일을 찾을 수 가 없고 또 어떤 것은 파이썬 소스의 영문을 그대로 건드려서 이건 아니다 싶어서 한글 번역을 했다. 사실 한글 번역은 귀찮은 작업인데 이런 작업을 하면서 더 알아가는 것도 있고 오픈소스에 기여를 하는 한 방편이기도 해서 진행을 했다.

![](LC_MESSAGES.png)

> <del>일단 기존에 사용하는 큐라를 한글로 바꾸려면 Cura설치폴더\\Cura\\resources\\locale 폴더에 위에서 받은 파일중 ko 폴더를 추가하고 큐라가 설치된 폴더아래 Cura 폴더 아래의 </del><strong><del>preferences.ini 파일에서 language 항목에 Korean으로 설정하면 된다.</del> 14.09버젼 부터는 언어 설정을 하는 옵션이 추가됨</strong>

![](Cura_Preference.png)

> 그리고 Cura 설치폴더\\Cura\\util\\resources.py 파일에 다음과 같이 Korean을 추가한다.

![](cura_resources.png)

혹시 누군가 이런 작업을 할 때 필요할 것 같아서 어떻게 한글화를 하는지에 대해 간단히 정리를 한다.

- [github](https://github.com/jbkim/Cura)에서 파일을 다운로드(github 우측 하단의 “Download ZIP”) 받거나, fork
- 다운로드 받은 코드에서 Cura\\resources\\locale\\ko 폴더를 Cura.po 파일을 [PoEdit](http://poedit.net/) 같은 프로그램으로 열어서 한글 수정
- ./update\_translation.sh 스크립트를 실행
- ./package.sh 스크립트를 실행
- <strong>큐라 한글 버젼실행 파일 <del>([Cura\_14.08.1-RC2](https://www.dropbox.com/s/ic3wqvfi6zr6kxb/Cura_14.08.1-RC2.exe?dl=0)) 다운로드 받기</del> – 프로그램 설치 후 First time run Wizard에서 언어를 Korean을 설정하면 한글로 설정이 된다. [14.09 버전다운로드](https://www.dropbox.com/s/f5hc16gzd1398rn/Cura_14.09.exe?dl=0), [관련 포스팅](/2014/11/3223/)</strong>

일단 Ultimaker의 Cura쪽에 full request를 해서 merge가 됐으니, 다음 버젼에서는 한글이 나올 수도… 그리고 윈도우즈/리눅스 및 맥에서 큐라 배포버젼을 만드는 방법은 다음 포스트에서 정리…
