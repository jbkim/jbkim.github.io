---
title: "우분투에 WMware Tools 설치"
date: 2016-05-07T07:42:22Z
lastmod: 2016-05-07T07:42:22Z
slug: "3649"
categories: ["임베디드 리눅스"]
tags: ["우분투", "WMware Tools", "Ubuntu"]
wp_id: 3649
orig_link: "http://openmicrolab.com/%ec%9a%b0%eb%b6%84%ed%88%ac%ec%97%90-wmware-tools-%ec%84%a4%ec%b9%98/"
missing_images: 0
---

만약 다음과 같은 메시지가 뜬다면 [이 링크](https://kb.vmware.com/selfservice/microsites/search.do?language=en_US&cmd=displayKC&externalId=1017687)의 내용을 참고 – 플로피 제거 및 CD/DVD를 삭제 및 다시 추가 후 진행

> VMware Tools installation cannot be started manually while Easy Install is in progress.

### 우분투에 WMware Tools 설치

Install WMware Tools 를 클릭하면 CD/DVD가 마운트 되됨는데, 여기에 있는 압축 파일을 copy후 풀어서 설치를 해야 한다.

> sudo mkdir /mnt/cdrom
> sudo mount /dev/cdrom /mnt/cdrom/
>
> cd /mnt/cdrom/
> cp VMwareTools-9.6.1-1378637.tar.gz ~
>
> cd ~
> tar xvzf VMwareTools-9.6.1-1378637.tar.gz
> cd vmware-tools-distrib/
> sudo ./vmware-install.pl
