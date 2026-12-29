---
title: "3D scanning with low cost thermal imaging sensors"
date: "2024-01-12T22:34:01"
date_gmt: "2024-01-12T22:34:01"
modified: "2024-01-12T22:50:18"
modified_gmt: "2024-01-12T22:50:18"
slug: "3d-scanning-with-low-cost-thermal-imaging-sensors"
original_url: "https://theinternetfoundation.net/?p=13305"
wp_type: post
wp_id: 13305
author: "Richard K Collins"
status: "publish"
categories:
  - "3D Scannning Replication"
  - "All Sky Cameras"
tags: []
comment_status: "open"
original_html_body: "13305-3d-scanning-with-low-cost-thermal-imaging-sensors.html"
exact_body: "the published HTML body is kept unchanged in 13305-3d-scanning-with-low-cost-thermal-imaging-sensors.html and repeated verbatim below"
---

# 3D scanning with low cost thermal imaging sensors

## Published body (exact HTML as returned by the WordPress REST API, interface markup included)

```html
<div class="default-style">
<p>I posted a comment just now. But I asked about the camera as well and how to get started</p>
<p>Thermal This: Washing Cold Hands in Hot Water<br />
<iframe loading="lazy" title="Thermal This: Washing Cold Hands in Hot Water" width="640" height="360" src="https://www.youtube.com/embed/k9O4Z-0_ouw?feature=oembed" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></p>
<p>Is the camera sensitive enough to image blood flow on the back of the hand, or neck or forehead? If the persons blood pressure changes, does that show up? Could it? If a very narrow temperature range is amplified and then ADCed to measure small precise changes? I want to buy one of these but your site does not clearly show what is needed to get a complete working system that can talk to Windows losslessly. I want to look at raw data, no &#8220;corrections&#8221;, &#8220;automatic gain control&#8221; or &#8220;filters&#8221;. Where can I get help to buy and use your devices? The cost of the camera is small compared to the time used up trying to read your site.</p>
<p>I bought a WaveShare 80&#215;62 USB Thermal sensor that uses processor from Meridian Innovation. But they only have a demo application, and no way to directly access the camera by USB/Serial. They told me the device has an Ascii language to read and write registers, but then I have to write the code to control the camera? And what computer language do I use for Windows.  I bought a FLIR sensor from <strong>Digikey</strong> but not sure how to use it.  The last few weeks have been busy.</p>
<p><img decoding="async" class="aspect-ratio" style="max-width: 100%;" src="https://webmail.networksolutionsemail.com/appsuite/api/mail/compose/draft.13525279bb0a49db889dfeb93e4db73c/attachments/2567bed38b594c00b720ef63838f1192" alt="" />I just want to set the camera in one place and let it run for a few weeks. Every hour write the data, but as it reads each frame  &#8211; gather and display and record frame statistics and cumulative statistics and changes. I made a camera based pulse oximeter some time ago, but only now have time to try thermal cameras.  I want to see how much data about the human body can be gathered by sets of thermal and other cameras.</p>
</div>
<div class="default-style">I will use an Windows 10 Pro, 4 core, Intel I7 computer with 32 G, 512G SSD, and 10 TB storage dedicated to that.  I have four of those systems for testing cameras, but got stuck trying to get lossless data from the cameras. I have a WaveShare MLX90640-D55 that just came in but it speaks I2C I think and not sure what way to read it. I have STM32 Nucleo, Pico, Pi3, Pi4, Nano and other boards but I have not tried to read I2C or SPI with any of them.  I have been wrapping up 25 years of the Internet Foundation and trying now to spend more time on &#8220;noise in sensors&#8221; which I have wanted to do more seriously now.</div>
<div class="default-style">
<p>I am on the Internet in many places.  Here is my Twitter(X) page that links to other places: @RichardKCollin2 at https://twitter.com/RichardKCollin2</p>
<p>I have made hundreds of videos to teach various things.  Only a few on YouTube. If I can get one (or more) of your systems to work for what I want to do, I can make videos of those, and post algorithms and tools on GitHub. I think the HackaDay.io groups would be interested.  I can post for gravity and geophysics, astronomy and solar groups I have met over the last 20 years.</p>
<p>But I need help getting data. There are beautiful things I can do with lossless (true raw) data, once I have it on the disk or in a stream with good handshaking and buffering. With easy ways to script the data collection schedule, settings, and processing of the data.</p>
<p>Richard Collins, The Internet Foundation</p>
</div>
```

## Markdown reading copy (derived by pandoc; not exact, see the HTML body above)

::: default-style
I posted a comment just now. But I asked about the camera as well and how to get started

Thermal This: Washing Cold Hands in Hot Water\

Is the camera sensitive enough to image blood flow on the back of the hand, or neck or forehead? If the persons blood pressure changes, does that show up? Could it? If a very narrow temperature range is amplified and then ADCed to measure small precise changes? I want to buy one of these but your site does not clearly show what is needed to get a complete working system that can talk to Windows losslessly. I want to look at raw data, no "corrections", "automatic gain control" or "filters". Where can I get help to buy and use your devices? The cost of the camera is small compared to the time used up trying to read your site.

I bought a WaveShare 80×62 USB Thermal sensor that uses processor from Meridian Innovation. But they only have a demo application, and no way to directly access the camera by USB/Serial. They told me the device has an Ascii language to read and write registers, but then I have to write the code to control the camera? And what computer language do I use for Windows.  I bought a FLIR sensor from **Digikey** but not sure how to use it.  The last few weeks have been busy.

![](https://webmail.networksolutionsemail.com/appsuite/api/mail/compose/draft.13525279bb0a49db889dfeb93e4db73c/attachments/2567bed38b594c00b720ef63838f1192){.aspect-ratio decoding="async" style="max-width: 100%;"}I just want to set the camera in one place and let it run for a few weeks. Every hour write the data, but as it reads each frame  -- gather and display and record frame statistics and cumulative statistics and changes. I made a camera based pulse oximeter some time ago, but only now have time to try thermal cameras.  I want to see how much data about the human body can be gathered by sets of thermal and other cameras.
:::

::: default-style
I will use an Windows 10 Pro, 4 core, Intel I7 computer with 32 G, 512G SSD, and 10 TB storage dedicated to that.  I have four of those systems for testing cameras, but got stuck trying to get lossless data from the cameras. I have a WaveShare MLX90640-D55 that just came in but it speaks I2C I think and not sure what way to read it. I have STM32 Nucleo, Pico, Pi3, Pi4, Nano and other boards but I have not tried to read I2C or SPI with any of them.  I have been wrapping up 25 years of the Internet Foundation and trying now to spend more time on "noise in sensors" which I have wanted to do more seriously now.
:::

::: default-style
I am on the Internet in many places.  Here is my Twitter(X) page that links to other places: \@RichardKCollin2 at https://twitter.com/RichardKCollin2

I have made hundreds of videos to teach various things.  Only a few on YouTube. If I can get one (or more) of your systems to work for what I want to do, I can make videos of those, and post algorithms and tools on GitHub. I think the HackaDay.io groups would be interested.  I can post for gravity and geophysics, astronomy and solar groups I have met over the last 20 years.

But I need help getting data. There are beautiful things I can do with lossless (true raw) data, once I have it on the disk or in a stream with good handshaking and buffering. With easy ways to script the data collection schedule, settings, and processing of the data.

Richard Collins, The Internet Foundation
:::
