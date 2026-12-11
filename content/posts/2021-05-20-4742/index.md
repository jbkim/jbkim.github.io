---
title: "Simplicity Studio 5 – 맥에서 이슈 해결"
date: 2021-05-20T02:52:19Z
lastmod: 2021-05-20T02:52:19Z
slug: "4742"
categories: ["Wireless", "Bluetooth"]
tags: ["Silab"]
wp_id: 4742
orig_link: "http://openmicrolab.com/simplicity-studio-5-%eb%a7%a5%ec%97%90%ec%84%9c-%ec%9d%b4%ec%8a%88-%ed%95%b4%ea%b2%b0/"
missing_images: 0
---

Silab 사의 개발 환경인 Simplicity Studio 5 를 맥(Big Sur)에서 사용시 프로젝트를 구성을 할 때 Bluetooth Configurator 가 제대로 안되고 에러가 난다.

> <em>An internal error occurred during: “Generating apack\_btConfig for <strong>project\_name</strong>“.</em>
>
> <em>Failed to generate setup apack\_btConfig exited with 134:</em>
>
> <em>dyld: Library not loaded: /System/Library/Frameworks/CoreFoundation.framework/Versions/A/CoreFoundation</em>
>
> <em>Referenced from: /Applications/Simplicity Studio.app/Contents/Eclipse/developer/adapter\_packs/python/bin/python3</em>
>
> <em>Reason: image not found</em>

문제를 해결하기 위해서는 <em>/Applications/Simplicity Studio.app/Contents/Eclipse/developer/adapter\_packs/python/bin/</em> 이 위치에 설치된 파이썬을 사용하지 않고 Python 3.6버전을 사용하고 이 버전에 심볼릭 링크를 거는 것이다.

> <strong>1. Create a python 3.6 anaconda environment. Activate it and find the location of python in the env.</strong>
>
> In my case, it is /Users/user\_name/opt/anaconda3/envs/studio/bin/python
>
> <strong>2. Soft link all python files to that location in the following location.</strong>
> /Applications/Simplicity Studio.app/Contents/Eclipse/developer/adapter\_packs/python/bin
>
> ln -s /Users/yaoyu/opt/anaconda3/envs/studio/bin/python ./python
>
> ln -s /Users/yaoyu/opt/anaconda3/envs/studio/bin/python ./python3
>
> ln -s /Users/yaoyu/opt/anaconda3/envs/studio/bin/python ./python3.6

참고: [https://www.silabs.com/community/software/simplicity-studio/forum.topic.topic.15.15.html/macos\_big\_sur\_support-UO87](https://www.silabs.com/community/software/simplicity-studio/forum.topic.topic.15.15.html/macos_big_sur_support-UO87)
