---
title: "Mixed-Signal PCB 디자인"
date: 2016-01-04T02:22:53Z
lastmod: 2016-01-04T02:22:53Z
slug: "3475"
categories: ["PCB", "Development"]
tags: ["pcb"]
wp_id: 3475
orig_link: "http://openmicrolab.com/mixed-signal-pcb-%eb%94%94%ec%9e%90%ec%9d%b8/"
missing_images: 0
---

아날로그와 디지털이 같이 있는 회로를 PCB 디자인 할때 필요한 사항

![www\_e2v\_com\_content\_uploads\_2014\_02\_0999A\_pdf](www_e2v_com_content_uploads_2014_02_0999A_pdf1.png)

![www\_e2v\_com\_content\_uploads\_2014\_02\_0999A\_pdf](www_e2v_com_content_uploads_2014_02_0999A_pdf.png)

• Do not split the ground plane, use one solid plane under both analog and digital sections of the board
• Use large area ground planes for low impedance current return paths
• Keep over 75% board area for the ground plane
• Separate analog and digital power planes
• Use solid ground planes next to power planes
• Locate all analogue components and lines over the analogue power plane and all digital components
and lines over the digital power plane
• Do not route traces over the split in the power planes, unless if traces that must go over the power
plane split must be on layers adjacent to the solid ground plane
• Think about where and how the ground return currents are actually flowing
• Partition your PCB with separate analog and digital sections
• Place components properly

관련자료: [http://dangerousprototypes.com/2016/01/03/app-note-design-considerations-for-mixed-signal-how-to-design-a-pcb-layout/](http://dangerousprototypes.com/2016/01/03/app-note-design-considerations-for-mixed-signal-how-to-design-a-pcb-layout/)
