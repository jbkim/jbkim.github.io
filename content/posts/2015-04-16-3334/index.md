---
title: "Github – Fork한  repo를 업데이트 하기"
date: 2015-04-16T07:55:25Z
lastmod: 2015-04-16T12:05:45Z
slug: "3334"
categories: ["Infomation", "Development"]
tags: ["github"]
wp_id: 3334
orig_link: "http://openmicrolab.com/github-fork%ed%95%9c-repo%eb%a5%bc-%ec%97%85%eb%8d%b0%ec%9d%b4%ed%8a%b8-%ed%95%98%ea%b8%b0/"
missing_images: 0
---

Github에서 Fork한 repo를 원본과 싱크를 맞추어 업데이트하려면… Fork한 repo를 셋업하고 local clone을 만든다.

```
$ git clone https://github.com/YOUR-USERNAME/xxxx.git
```

그리고 이것을 original과 sync하려면 먼저 리모트 설정하고 패치를 하면 된다. local clone의 위치로 이동을 하고..

```
$ git remote add upstream https://github.com/xxxx/xxxx.git
```

확인

```
$ git remote -v
# origin    https://github.com/YOUR_USERNAME/YOUR_FORK.git (fetch)
# origin    https://github.com/YOUR_USERNAME/YOUR_FORK.git (push)
# upstream  https://github.com/ORIGINAL_OWNER/ORIGINAL_REPOSITORY.git (fetch)
# upstream  https://github.com/ORIGINAL_OWNER/ORIGINAL_REPOSITORY.git (push)
```

패치

```
$ git fetch upstream
# remote: Counting objects: 75, done.
# remote: Compressing objects: 100% (53/53), done.
# remote: Total 62 (delta 27), reused 44 (delta 9)
# Unpacking objects: 100% (62/62), done.
# From https://github.com/ORIGINAL_OWNER/ORIGINAL_REPOSITORY
#  * [new branch]      master     -> upstream/master
```

체크아웃

```
$ git checkout -b master
# Switched to branch 'master'
```

참고

[https://help.github.com/articles/fork-a-repo/](https://help.github.com/articles/fork-a-repo/)

[https://help.github.com/articles/syncing-a-fork/](https://help.github.com/articles/syncing-a-fork/)
