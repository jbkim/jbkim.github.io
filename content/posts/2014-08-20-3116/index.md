---
title: "Xcode, Pip, Virtualenv, VirtualenvWrapper 설치하기"
date: 2014-08-20T02:39:34Z
lastmod: 2015-02-09T04:57:12Z
slug: "3116"
categories: ["Development", "Tool"]
tags: ["Python deplyment", "Pip", "Virtualenv", "VirtualenvWrapper"]
wp_id: 3116
orig_link: "http://openmicrolab.com/xcode-pip-virtualenv-virtualenvwrapper-%ec%84%a4%ec%b9%98%ed%95%98%ea%b8%b0/"
missing_images: 0
---

### Xcode

Xcode와 Xcode command line tool은 Mac에서 개발을 하려면 필요한 툴. App Store에서 다운로드해서 설치한다. Xcode의 설치여부를 확인하는 방법

```
$ xcode-select -p
```

설치가 되어있으면 다음과 같이 표시가 된다.

```
/Applications/Xcode.app/Contents/Developer
```

Command line tool은 다음과 같이 해서 설치를 하는데, /Library/Developer/CommandLineTool/ 위치에 설치가 된다.

```
xcode-select —install
```

gcc의 버젼 확인

```
$ gcc --version
Python deployment를 위한 툴인 pip, virtualenv, virtualwrapper의 설치
```

### [Pip](https://pypi.python.org/pypi/pip)

```
sudo easy_install pip
```

### [Vitualenv](https://pypi.python.org/pypi/virtualenv)

```
sudo pip install virtualenv
```

### [VitualenvWrapper](https://bitbucket.org/dhellmann/virtualenvwrapper)

```
sudo pip install virtualenvwrapper
```

.virtualenvs 폴더를 만든다.

```
cd $HOME
mkdir .virtualenvs
```

Shell이 virtualenvwrapper.sh를 로드하도록 하기 위해 다음과 같이 작업

```
vi .bash_login
```

다음 내용을 적고 저장.

```
source /usr/local/bin/virtualenvwrapper.sh
```
