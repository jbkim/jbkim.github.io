---
title: "무료 8051 컴파일러 – SDCC"
date: 2011-02-08T02:14:47Z
lastmod: 2011-02-08T02:14:47Z
slug: "1762"
categories: ["Open Source Hardware"]
tags: ["keil", "8051", "SDCC", "Small Device C Compiler", "무료 컴파일러"]
wp_id: 1762
orig_link: "http://openmicrolab.com/%eb%ac%b4%eb%a3%8c-8051-%ec%bb%b4%ed%8c%8c%ec%9d%bc%eb%9f%ac-sdcc/"
missing_images: 0
---

SDCC는 Small Device C Compiler의 약자입니다. GPL 라이센스를 따르는 free open source software입니다.
그리고 8051뿐만 아니라 motolora 60HC08 시리즈와 Microchip PIC16, PIC18시리즈도 지원을 하며, Linux, Windows, MAC OS를 지원하네요. 관련자료는 =\> [http://sdcc.sourceforge.net/](http://sdcc.sourceforge.net/) 에서 찾을 수 있습니다.

[http://sourceforge.net/projects/sdcc/files/](http://sourceforge.net/projects/sdcc/files/) 에서 사용하는 OS 맞는 버젼을 다운받으시고 인스톨하시면 됩니다.
압축이 풀린 폴더에는 다음과 같은 내용의 파일들이 설치 됩니다.

<strong>In \<installdir\>/bin:</strong>
sdcc – The compiler.
sdcpp – The C preprocessor.
sdas8051 – The assembler for 8051 type processors.
sdasz80, sdasgb – The Z80 and GameBoy Z80 assemblers.
sdas6808 – The 6808 assembler.
sdld -The linker for 8051 type processors.
sdldz80, sdldgb – The Z80 and GameBoy Z80 linkers.
sdld6808 – The 6808 linker.
s51 – The ucSim 8051 simulator.
sz80 – The ucSim Z80 simulator.
shc08 – The ucSim 6808 simulator.
sdcdb – The source debugger.
sdcclib – A tool for creating sdcc libraries
asranlib – A tool for indexing sdcc ar libraries
packihx – A tool to pack (compress) Intel hex files.
makebin – A tool to convert Intel Hex file to a binary and GameBoy binary image file format.
<strong>In \<installdir\>/share/sdcc/include</strong>
the include files
<strong>In \<installdir\>/share/sdcc/non-free/include</strong>
the non-free include files
<strong>In \<installdir\>/share/sdcc/lib</strong>
the src and target subdirectories with the precompiled relocatables.
<strong>In \<installdir\>/share/sdcc/non-free/lib</strong>
the src and target subdirectories with the non-free precompiled relocatables.
<strong>In \<installdir\>/share/sdcc/doc</strong>
the documentation

인스톨과정에서 PATH 설정이 되며, 해당 소스가 있는 폴더에서 각 실행 파일을 실행시키면 되는데, 일반적으로 make 파일을 만들어서 사용합니다.

메뉴얼을 보니 Microsoft Visual C++ 6.0/NET (MSVC)에 연결을 해서 사용하는 방법도 있습니다.

cfile30.uf.1576FA424D50A67D272F09.pdf

직접 사용을 해보니 예전에는 에러가 많았는데 이제는 어느 정도 안정화 되가는 느낌이네요.
