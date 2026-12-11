---
title: "Slic3r 빌드 하기"
date: 2016-10-24T08:29:34Z
lastmod: 2016-10-24T08:29:34Z
slug: "3781"
categories: ["3D Printer"]
tags: ["3D 프린팅", "Cura", "Slic3r", "3D Printing", "Slic3r 빌드", "슬라이서"]
wp_id: 3781
orig_link: "http://openmicrolab.com/slic3r-%eb%b9%8c%eb%93%9c-%ed%95%98%ea%b8%b0/"
missing_images: 0
---

3D 프린팅을 위한 슬라이서 프로그램인 [Slic3r](http://slic3r.org/)는 오픈소스로 [github](https://github.com/alexrj/Slic3r)에 코드가 공개되어 있다. 물론 각 OS에 맞는 실행파일을 다운로드해서 사용이 가능하지만 github에 공개된 코드를 빌드해서 사용이 가능하다. Windows, Mac, Linux 등 3가지 OS에서 빌드가 가능하며, Mac OS X에서 빌드하는 방법은[https://github.com/alexrj/Slic3r/wiki/Running-Slic3r-from-git-on-OS-X](https://github.com/alexrj/Slic3r/wiki/Running-Slic3r-from-git-on-OS-X)에 정리되어 있다.

Slic3r는 C++ 과 Perl로 작성이 되어 있다.

> The core geometric algorithms and data structures are written in C++, and Perl is used for high-level flow abstraction, GUI and testing.

그리고 다음과 같은 기능이 있다.

Key features are:

- <strong>multi-platform</strong> (Linux/Mac/Win) and packaged as standalone-app with no dependencies required
- complete <strong>command-line interface</strong> to use it with no GUI
- multi-material <strong>(multiple extruders)</strong> object printing
- multiple G-code flavors supported (RepRap, Makerbot, Mach3, Machinekit etc.)
- ability to plate <strong>multiple objects having distinct print settings</strong>
- <strong>multithread</strong> processing
- <strong>STL auto-repair</strong> (tolerance for broken models)
- wide automated unit testing

Other major features are:

- combine infill every ‘n’ perimeters layer to speed up printing
- <strong>3D preview</strong> (including multi-material files)
- <strong>multiple layer heights</strong> in a single print
- <strong>spiral vase</strong> mode for bumpless vases
- fine-grained configuration of speed, acceleration, extrusion width
- several infill patterns including honeycomb, spirals, Hilbert curves
- support material, raft, brim, skirt
- <strong>standby temperature</strong> and automatic wiping for multi-extruder printing
- customizable <strong>G-code macros</strong> and output filename with variable placeholders
- support for <strong>post-processing scripts</strong>
- <strong>cooling logic</strong> controlling fan speed and dynamic print speed

이중 auto-repair기능에 대한 설명은 [메뉴얼](http://manual.slic3r.org/advanced/repairing-models)에 나와있는데, 홀이 있거나 앞뒤가 뒤바뀐 경우 자동으로 repair한다. 이 기능을 off하는 방법은 없다. 이외 추가적으로 Netfabb이나 FreeCAD도 추천을 하고 있다.

> If the 3D mesh described in the model contains holes, or edges are misaligned (known as being non-manifold), then Slic3r may have problems working on it.
