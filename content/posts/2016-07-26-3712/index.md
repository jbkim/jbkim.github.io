---
title: "Delta 3D Printer – Delta segmentation"
date: 2016-07-26T02:35:16Z
lastmod: 2016-07-26T02:35:16Z
slug: "3712"
categories: ["3D Printer"]
tags: ["Delta 3D Printer", "Delta segmentation"]
wp_id: 3712
orig_link: "http://openmicrolab.com/delta-3d-printer/"
missing_images: 0
---

![](err_zbacua.png)

Notice the chart shows the worst possible cases on a line in XY plane from a tower base to the opposite side of the build area. The chart looks so funny because the maximum speeds are defined for the carriage movement (not for the platform movement). About 10 cm from the tower base the speed limiting tower is switched.
The errors happen because firmware uses linear approximation for function <strong>sqrt(R^2-x^2)</strong>. The tower position errors will result in errors in cartesian X, Y, Z coordinates. The nearer you are to a tower the more the tower error will contribute to the cartesian Z error. The more far away you are from a tower the more the error will contribute to the cartesian X/Y error. You see the worst case is about 10 cm from tower, and this will result to about 0.05 mm Z-error and 0.025 mm X/Y error. Add stepper errors of about 0.006 mm, slack in the system, and dynamic errors because of acceleration \<-\> flexibility.
