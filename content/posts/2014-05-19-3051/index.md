---
title: "CAM350으로 2개의 거버를 하나로 합치기"
date: 2014-05-19T05:13:01Z
lastmod: 2015-04-22T06:11:10Z
slug: "3051"
categories: ["Development", "Tool"]
tags: ["Eagle CAD", "거버", "CAM350", "gerber", "panelizing"]
wp_id: 3051
orig_link: "http://openmicrolab.com/cam350%ec%9c%bc%eb%a1%9c-2%ea%b0%9c%ec%9d%98-%ea%b1%b0%eb%b2%84%eb%a5%bc-%ed%95%98%eb%82%98%eb%a1%9c-%ed%95%a9%ec%b9%98%ea%b8%b0/"
missing_images: 0
---

- 첫번째 거버 파일을 auto import후 CAM 파일로 저장하는데, 좌표 계산을 쉽게하기 위해 <strong>Edit \>\> Change Origin</strong>하여 원점을 맞춘다. Auto import를 할때 NC drill data는 선택하지 말고 따로 불러와서 저장을 한다. Eagle CAD의 경우 확장자는 drd이다.
- 두번째 거버 파일도 auto import후 CAM 파일로 저장
- 첫번째 CAM 파일을 불러온 후 <strong>File \>\> Merge</strong>하여 두번째 파일을 불러오는데, 각각의 레이어를 맞춘다.
- 불러온 데이터를 원하는 위치에 올린다. 이때 <strong>Setting \>\> View Option의 “View merged Databases”</strong>를 선택해 놓으면 불러온 거버 파일을 이미지로 볼 수 있다.
- 불러온 거버 데이터는 merged data이므로 이것을 풀어야 한다. <strong>Edit \>\> Change \>\> Explode \>\> Merged database</strong>를 선택후 커서가 십자 표시가 되면 불러온 거버파일을 선택한다.
- 이제 각 레이어 별로 선택을 해 보면서 제대로 Merge가 됐는지 확인한다.
- <strong>Export \>\> gerber Data… Export \>\> Drill Data…</strong>를 하여 데이터를 저장한다.
- 저장된 Merged 된 거버 데이터를 불러와서 제대로 되어 있는 지 확인한다.

참고 자료: [http://www.elecrow.com/wiki/index.php?title=How\_to\_panelize\_PCBs\_with\_CAM350](http://www.elecrow.com/wiki/index.php?title=How_to_panelize_PCBs_with_CAM350)

### 관련자료

<iframe src="https://www.youtube.com/embed/QUB99I5Moxc?list=PLJIaD-46rS6V7v_zKIyThQHpT4mI2QHDy" width="560" height="315" frameborder="0" allowfullscreen loading="lazy"></iframe>

<iframe src="https://www.youtube.com/embed/rJgJoTwkox4?list=PLJIaD-46rS6V7v_zKIyThQHpT4mI2QHDy" width="560" height="315" frameborder="0" allowfullscreen loading="lazy"></iframe>
