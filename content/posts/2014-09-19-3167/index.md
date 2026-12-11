---
title: "3D 프린팅용 오픈소스 소프트웨어"
date: 2014-09-19T03:32:33Z
lastmod: 2014-09-19T03:34:27Z
slug: "3167"
categories: ["3D Printer"]
tags: ["3D 프린팅", "3d printer", "소프트웨어", "Cura", "큐라", "Slic3r", "Skeinforge", "Kisslicer", "printrun", "ReplicatorG"]
wp_id: 3167
orig_link: "http://openmicrolab.com/3d-%ed%94%84%eb%a6%b0%ed%8c%85%ec%9a%a9-%ec%98%a4%ed%94%88%ec%86%8c%ec%8a%a4-%ec%86%8c%ed%94%84%ed%8a%b8%ec%9b%a8%ec%96%b4/"
missing_images: 0
---

3D 프린팅을 위해서는 4가지 소프트웨어가 필요하다.

1. 프린팅할 물체를 모델링 하는 소프트웨어
2. 이 3D 모델을 각 레이어 별로 잘라주는 슬라이스 소프트웨어 – STL파일을 G코드로 변환
3. G 코드를 프린터로 전송해 주는 프로그램 – 보통 3D printing host software라고 부른다.
4. 3D 프린터에 내장되어 있는 펌웨어

일단 1번은 디자인을 위한 것이고 4번은 기기에서 돌아가는 소프트웨어 이니 논외로 하고 슬라이서 프로그램과 호스트 프로그램을 살펴보자. 일반적으로 이 두 프로그램이 합쳐져 있다. 즉 호스트 프로그램에서 슬라이서 프로그램을 가져다 쓰는 형태이다.

### 3D 슬라이서 프로그램

#### [Slic3r](http://slic3r.org/)

#### ![](slic3r.jpg)

#### [Skeinforge](http://reprap.org/wiki/Skeinforge)

#### ![](skeinforge.png)

#### [KISSlicer](http://kisslicer.com/)

![](kisslicer.jpg)

> <strong>[2013년에 포스팅된 메이크진의 블로그](http://makezine.com/magazine/guide-to-3d-printing-2014/know-your-slicing-and-control-software-for-3d-printers/)에 보면 Slic3r가 50%이상 사용이되고 Skeinforge, KISSlicer 가 각각 10%대로 사용이 된다.</strong>

### 3D 프린팅 호스트 프로그램

#### [Repetier-Host](http://www.repetier.com/)

#### ![](repetier-host.jpg)

#### [PrintRun](http://reprap.org/wiki/Printrun)

#### ![](printrun.png)

#### [ReplicatorG](http://replicat.org/)

![](replicatorg.png)

> <strong>Repetier-Host가 약 33%, PrintRun이 약 18%, ReplicatorG는 5%정도 사용이 되는데 ReplicatorG는 2012년에 이후로는 업데이트가 없다.</strong>

이 외에 [Ultimaker](https://www.ultimaker.com/) 사에서 나온 [Cura](http://software.ultimaker.com/)가 있는데, 인터페이스가 간단하고 자체 엔진을 사용한다. 물론 오픈소스이고 [코드](https://github.com/daid/Cura)가 공개되어 있다.

![](Cura_-_14_07.png)
