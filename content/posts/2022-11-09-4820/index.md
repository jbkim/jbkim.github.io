---
title: "GUI 프로그램 솔루션"
date: 2022-11-09T07:58:50Z
lastmod: 2022-11-09T07:58:50Z
slug: "4820"
categories: ["Uncategorized"]
tags: []
wp_id: 4820
orig_link: "http://openmicrolab.com/gui-%ed%94%84%eb%a1%9c%ea%b7%b8%eb%9e%a8-%ec%86%94%eb%a3%a8%ec%85%98/"
missing_images: 0
---

PC에서 GUI 프로그램을 만들 수 있는 툴은 많지만 그중에서 맥, 윈도우즈, 리눅스등 멀티 플랫폼을 지원하는 툴중에서 라이브러리 지원이 잘 되어 있고 많이 사용되는 툴은 Qt와 openframworks 인 것 같다. 둘다 C++ 인테 Qt의 경우 PyQt 또는 PySide로 파이썬으로 개발이 가능하다.
그리고 Qt Designer로 GUI를 설계하고 파이썬 코드에서 불러와서 사용이 가능하다. Qt Designer는 윈도우즈의 경우 아나콘다가 설치되면 같이 설치되지만 맥에서는 그렇지 않아서 https://build-system.fman.io/qt-designer-download 에서 다운로드 가능한다.

### 블루투스 관련된 라이브러리

- [QtBluetooth](https://docs.huihoo.com/pyqt/PyQt5/QtBluetooth.html#PyQt5-QtBluetooth)
- 참고할 코드 : [https://gist.github.com/StefanD986/1b00e6c078516a60e5e3e691903b9051](https://gist.github.com/StefanD986/1b00e6c078516a60e5e3e691903b9051)
- [Bluetooth Chat Example](https://doc.qt.io/qtforpython/overviews/qtbluetooth-btchat-example.html#bluetooth-chat-example)

### GUI 관련 예제

GUI 관련된 예제들은 기본적인 것만 확인하고 필요한 것이 있을때 참고하면 된다.

- [https://github.com/SebinLee/PyQt5forBeginner](https://github.com/SebinLee/PyQt5forBeginner)
- [PyQt5 Tutorial – 파이썬으로 만드는 나만의 GUI 프로그램](https://wikidocs.net/book/2165)

### Qt Designer 관련 참고

- [초보자를 위한 Python GUI 프로그래밍 PyQt5](https://wikidocs.net/book/2944)
- [https://www.pythonguis.com/tutorials/pyqt6-first-steps-qt-designer/](https://www.pythonguis.com/tutorials/pyqt6-first-steps-qt-designer/)
