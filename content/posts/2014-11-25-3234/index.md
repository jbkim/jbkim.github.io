---
title: "OS X 10.10 요세미티에서 Homebrew 문제"
date: 2014-11-25T12:52:09Z
lastmod: 2014-11-25T12:52:09Z
slug: "3234"
categories: ["Infomation", "Development"]
tags: ["Homebrew", "brew"]
wp_id: 3234
orig_link: "http://openmicrolab.com/os-x-10-10-%ec%9a%94%ec%84%b8%eb%af%b8%ed%8b%b0%ec%97%90%ec%84%9c-homebrew-%eb%ac%b8%ec%a0%9c/"
missing_images: 0
---

요세미티로 업데이트가 되면서 brew가 이상해졌다. 대략 아래와 같은 에러메시지가 나온다.

> /usr/local/bin/brew: /usr/local/Library/brew.rb: /System/Library/Frameworks/Ruby.framework/Versions/1.8/usr/bin/ruby: bad interpreter: No such file or directory /usr/local/bin/brew: line 26: /usr/local/Library/brew.rb: Undefined error: 0

일단 Xocde를 업데이트하고 Xcode command line tool도 업데이트 했는데 해결책은 그게 아니고… brew.rb 파일을 수정하면 된다.

/usr/local/Library/brew.rb 파일을 열어서 첫째줄의

> #!/System/Library/Frameworks/Ruby.framework/Versions/1.8/usr/bin/ruby -W0
>
> 를 다음과 같이 수정한다.
> #!/System/Library/Frameworks/Ruby.framework/Versions/Current/usr/bin/ruby -W0

그 다음에

> brew update
