---
title: "Iotivity에서 gerrit 설정"
date: 2018-08-13T08:38:37Z
lastmod: 2018-08-13T08:54:57Z
slug: "4384"
categories: ["IoT"]
tags: ["IOT", "Iotivity", "gerrit"]
wp_id: 4384
orig_link: "http://openmicrolab.com/iotivity%ec%97%90%ec%84%9c-gerrit-%ec%84%a4%ec%a0%95/"
missing_images: 0
---

Iotivity에서 gerrit설정 및 git을 이용해 코드를 가져오는 방법

### Step 1: [linuxfoundation.org](http://linuxfoundation.org) 에서 회원가입

### Step 2: Create SSH keys

```
$ ssh-keygen -t rsa -C "Your name <your_email_address>"
```

~/.ssh의 위치에 id\_rsa와 id\_rsa.pub가 생성이 된다. 참고로 맥에서 숨김 파일을 보려면 SHIFT + CMD + .

### Step 3: Setting up SSH

~/.ssh/config 파일을 다음과 같이 생성한다.

```
Host gerrit.iotivity.org
    Hostname "gerrit.iotivity.org"
    IdentityFile ~/.ssh/id_rsa
    User <Linux Foundation ID>
    Port 29418
```

### Step 3: Upload SSH public key to Gerrit and Register personal info

[IoTivity Gerrit](https://gerrit.iotivity.org/)에 로그인을 한후 Settings 메뉴에서 id\_rsa.pub 파일의 내용 copy & paste 한다.

![](gerrit_gpenrd.png)

### Step 4: Verify your SSH connection

```
$ ssh gerrit.iotivity.org
```

터미널에서 다음과 같은 메시지가 나오면 성공

```
****    Welcome to Gerrit Code Review    ****
```

### Step 5: Clone code

```
$ git clone https://gerrit.iotivity.org/gerrit/iotivity
```

```
$ cd iotIvity
```

```
$ git clone https://github.com/intel/tinycbor.git extlibs/tinycbor/tinycbor -b v0.5.1
```

```
$ git clone https://github.com/ARMmbed/mbedtls.git extlibs/mbedtls/mbedtls -b mbedtls-2.4.2
```

```
$ sudo apt-get install autoconf libtool doxygen valgrind wget unzip libboost-dev libboost-program-options-dev libboost-thread-dev uuid-dev libexpat1-dev libglib2.0-dev libsqlite3-dev libcurl4-gnutls-dev
```

$ sudo apt-get install scons

<strong>참고</strong> [https://wiki.iotivity.org/how\_to\_use\_gerrit](https://wiki.iotivity.org/how_to_use_gerrit)
