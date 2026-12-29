---
title: "Models at CCMC, Vitmo ModelWeb Browser Results, Fundamental constants and equations used"
date: "2022-02-06T07:36:23"
date_gmt: "2022-02-06T07:36:23"
modified: "2022-02-06T07:55:06"
modified_gmt: "2022-02-06T07:55:06"
slug: "models-at-ccmc-vitmo-modelweb-browser-results-fundamental-constants-and-equations-used"
original_url: "https://theinternetfoundation.net/?p=3146"
wp_type: post
wp_id: 3146
author: "Richard K Collins"
status: "publish"
categories:
  - "Collaborative Model and Data"
  - "Global Climate Change"
  - "Internet Best Practices"
  - "Internet efficiency"
  - "Open Algorithm Development"
  - "Symbolic Mathematics"
  - "Visualizations Simulations"
  - "Web Policies Internet Polices"
tags: []
comment_status: "open"
original_html_body: "3146-models-at-ccmc-vitmo-modelweb-browser-results-fundamental-constants-and-equation.html"
exact_body: "the published HTML body is kept unchanged in 3146-models-at-ccmc-vitmo-modelweb-browser-results-fundamental-constants-and-equation.html and repeated verbatim below"
---

# Models at CCMC, Vitmo ModelWeb Browser Results, Fundamental constants and equations used

## Published body (exact HTML as returned by the WordPress REST API, interface markup included)

```html
<div class="default-style">Hello,</div>
<div class="default-style"></div>
<div class="default-style" style="padding-left: 40px;">I was enjoying your model site.  One of the better ones on the Internet in terms of ease of use and clarity.</div>
<div class="default-style" style="padding-left: 40px;"></div>
<div class="default-style" style="padding-left: 40px;">The only thing that I would like different is to have parameters in the generated URL, so that I can bookmark a run and go back to it again, without manually entering the settings.</div>
<div class="default-style" style="padding-left: 40px;"></div>
<div class="default-style" style="padding-left: 80px;">
<p><a href="https://ccmc.gsfc.nasa.gov/cgi-bin/modelweb/models/vitmo_model.cgi?Model=IGRF&amp;Year=2022&amp;Lat=45.00&amp;Lon=270.00&amp;Height=0.0$start=0.00&amp;stop=10000.00&amp;step=1.00">https://ccmc.gsfc.nasa.gov/cgi-bin/modelweb/models/vitmo_model.cgi?Model=IGRF&amp;Year=2022&amp;Lat=45.00&amp;Lon=270.00&amp;Height=0.0&amp;start=0.00&amp;stop=10000.00&amp;step=1.00&amp;selected=all</a>&amp;By=height</p>
<p>I chose this example because it stopped at 500.  So my guess is there is hard-coded line limit of 500 lines per run?</p>
<p>I was going to run two of these really close to each other and look at the differences.  And at different years or days.</p>
</div>
<div class="default-style" style="padding-left: 40px;"></div>
<div class="default-style" style="padding-left: 40px;">It would be nice to add user calculations for columns.  I added the total magnetic pressure in microPascals.</div>
<div class="default-style" style="padding-left: 40px;"></div>
<div class="default-style" style="padding-left: 80px;">Pressure_microPascal = PascalsPerSquareNanoTesla * B_total_nanoTesla^2</div>
<div class="default-style"></div>
<div class="default-style" style="padding-left: 80px;">PascalsPerSquareNanoTesla = 10^6*((1/10^9)^2)/(2*mu0)</div>
<div class="default-style" style="padding-left: 80px;"></div>
<div class="default-style" style="padding-left: 80px;">mu0 = 1.25663706212E-6 Newtons/Ampere^2 called &#8220;vacuum magnetic permeability&#8221; at <a href="https://physics.nist.gov/cgi-bin/cuu/Value?eqmu0">https://physics.nist.gov/cgi-bin/cuu/Value?eqmu0</a> with notes at <a href="https://en.wikipedia.org/wiki/Vacuum_permeability">https://en.wikipedia.org/wiki/Vacuum_permeability</a></div>
<div class="default-style" style="padding-left: 80px;"></div>
<div class="default-style" style="padding-left: 40px;">I have been encouraging groups to have a common core of fundamental constants and references accessible across the Internet.  ONE value and all the backup information by hover.</div>
<div class="default-style" style="padding-left: 80px;"></div>
<div class="default-style" style="padding-left: 80px;">(&#8220;vacuum magnetic permeability&#8221; OR &#8220;vacuum permeability&#8221; OR &#8220;magnetic permeability of vacuum&#8221; OR &#8220;permeability of vacuum&#8221; OR &#8220;permeability of the vacuum&#8221;) has <strong>594,000</strong> entry points (Google, 6 Feb 2022, GMT 7:28 am)</div>
<div class="default-style" style="padding-left: 120px;"></div>
<div class="default-style" style="padding-left: 80px;">site:nasa.gov (&#8220;vacuum magnetic permeability&#8221; OR &#8220;vacuum permeability&#8221; OR &#8220;magnetic permeability of vacuum&#8221; OR &#8220;permeability of vacuum&#8221; OR &#8220;permeability of the vacuum&#8221;) has <strong>867 </strong>entry points</div>
<div class="default-style" style="padding-left: 80px;"></div>
<div class="default-style" style="padding-left: 80px;">site:nasa.gov &#8220;speed of light&#8221; has <strong>16,200</strong> entry points. And an uncountable number of references embedded in software as only values.</div>
<div class="default-style" style="padding-left: 80px;"></div>
<div class="default-style" style="padding-left: 80px;">site:nasa.gov (&#8220;2.99792458&#8221; OR &#8220;299792458&#8221;) has <strong>257 </strong>entry <strong>points</strong></div>
<div class="default-style" style="padding-left: 80px;"></div>
<div class="default-style" style="padding-left: 80px;">(&#8220;2.99792458&#8221; OR &#8220;299792458&#8221;) has <strong>573,000</strong> entry points</div>
<div class="default-style" style="padding-left: 40px;"></div>
<div class="default-style" style="padding-left: 40px;">Even if only NASA kept one set of constants, the time to resolve dependencies and references in NASA models would be reduced.  On the Internet many tiny actions such as tracing constants are repeated billions of times. Worse, tiny variations creep in, as people hard code partially remembered values into files, programs and calculations.</div>
<div class="default-style" style="padding-left: 40px;"></div>
<div class="default-style" style="padding-left: 40px;">A name server looks up the IP address for a name string.  A &#8220;constants server&#8221; could do the same for fundamental constants, equations, datasets. Not hard for an exascale server, or simple mirrors.  It is the consistency that matters, but not slavish &#8220;one size for all&#8221;.  I recommend finding all the living examples, documenting them, and offering links to standard mirrors.  I think NIST <a href="https://physics.nist.gov/cuu/Constants/index.html">https://physics.nist.gov/cuu/Constants/index.html</a> sets a bad example for the whole Internet. Everything requires human eyeballs and typing and clicking. And the results cannot be referenced with a usable value AND links to all the background.</div>
<div class="default-style" style="padding-left: 40px;"></div>
<div class="default-style" style="padding-left: 80px;">site:GitHub.com &#8220;speed of light&#8221; has <strong>10,500</strong> entry points</div>
<div class="default-style" style="padding-left: 80px;"></div>
<div class="default-style" style="padding-left: 80px;">(&#8220;Coulomb&#8217;s law&#8221; OR &#8220;Coulombs law&#8221;) has <strong>1.01 Million</strong> entry points</div>
<div class="default-style" style="padding-left: 80px;"></div>
<div class="default-style" style="padding-left: 80px;">site:wikipedia.org &#8220;Fourier transform&#8221; has <strong>8,490</strong> entry points.  ( Would you consider that &#8220;curated&#8221;? )</div>
<div class="default-style" style="padding-left: 80px;"></div>
<div class="default-style" style="padding-left: 80px;">Yes, there are many human languages, programming languages and sites. But once started, it gets easier quickly, reaches an operating point and provides a reference for future developments.</div>
<div class="default-style" style="padding-left: 80px;"></div>
<div class="default-style" style="padding-left: 80px;">&#8220;bose einstein&#8221; has <strong>2.31 Million</strong> entry points. Those users are not all working together and many just mention and do not trace or connect.</div>
<div class="default-style" style="padding-left: 80px;"></div>
<div class="default-style" style="padding-left: 40px;">It would be interesting to look at the use of all constants, equations and values on NASA.gov and all its contractors.  Probably a mess. But I have found that if you just start, and keep at something, it usually gets done.</div>
<div class="default-style" style="padding-left: 80px;"></div>
<div class="default-style">Richard Collins, The Internet Foundation</div>
```

## Markdown reading copy (derived by pandoc; not exact, see the HTML body above)

::: default-style
Hello,
:::

::: default-style
:::

::: {.default-style style="padding-left: 40px;"}
I was enjoying your model site.  One of the better ones on the Internet in terms of ease of use and clarity.
:::

::: {.default-style style="padding-left: 40px;"}
:::

::: {.default-style style="padding-left: 40px;"}
The only thing that I would like different is to have parameters in the generated URL, so that I can bookmark a run and go back to it again, without manually entering the settings.
:::

::: {.default-style style="padding-left: 40px;"}
:::

::: {.default-style style="padding-left: 80px;"}
[https://ccmc.gsfc.nasa.gov/cgi-bin/modelweb/models/vitmo_model.cgi?Model=IGRF&Year=2022&Lat=45.00&Lon=270.00&Height=0.0&start=0.00&stop=10000.00&step=1.00&selected=all](https://ccmc.gsfc.nasa.gov/cgi-bin/modelweb/models/vitmo_model.cgi?Model=IGRF&Year=2022&Lat=45.00&Lon=270.00&Height=0.0$start=0.00&stop=10000.00&step=1.00)&By=height

I chose this example because it stopped at 500.  So my guess is there is hard-coded line limit of 500 lines per run?

I was going to run two of these really close to each other and look at the differences.  And at different years or days.
:::

::: {.default-style style="padding-left: 40px;"}
:::

::: {.default-style style="padding-left: 40px;"}
It would be nice to add user calculations for columns.  I added the total magnetic pressure in microPascals.
:::

::: {.default-style style="padding-left: 40px;"}
:::

::: {.default-style style="padding-left: 80px;"}
Pressure_microPascal = PascalsPerSquareNanoTesla \* B_total_nanoTesla\^2
:::

::: default-style
:::

::: {.default-style style="padding-left: 80px;"}
PascalsPerSquareNanoTesla = 10\^6\*((1/10\^9)\^2)/(2\*mu0)
:::

::: {.default-style style="padding-left: 80px;"}
:::

::: {.default-style style="padding-left: 80px;"}
mu0 = 1.25663706212E-6 Newtons/Ampere\^2 called "vacuum magnetic permeability" at <https://physics.nist.gov/cgi-bin/cuu/Value?eqmu0> with notes at <https://en.wikipedia.org/wiki/Vacuum_permeability>
:::

::: {.default-style style="padding-left: 80px;"}
:::

::: {.default-style style="padding-left: 40px;"}
I have been encouraging groups to have a common core of fundamental constants and references accessible across the Internet.  ONE value and all the backup information by hover.
:::

::: {.default-style style="padding-left: 80px;"}
:::

::: {.default-style style="padding-left: 80px;"}
("vacuum magnetic permeability" OR "vacuum permeability" OR "magnetic permeability of vacuum" OR "permeability of vacuum" OR "permeability of the vacuum") has **594,000** entry points (Google, 6 Feb 2022, GMT 7:28 am)
:::

::: {.default-style style="padding-left: 120px;"}
:::

::: {.default-style style="padding-left: 80px;"}
site:nasa.gov ("vacuum magnetic permeability" OR "vacuum permeability" OR "magnetic permeability of vacuum" OR "permeability of vacuum" OR "permeability of the vacuum") has **867** entry points
:::

::: {.default-style style="padding-left: 80px;"}
:::

::: {.default-style style="padding-left: 80px;"}
site:nasa.gov "speed of light" has **16,200** entry points. And an uncountable number of references embedded in software as only values.
:::

::: {.default-style style="padding-left: 80px;"}
:::

::: {.default-style style="padding-left: 80px;"}
site:nasa.gov ("2.99792458" OR "299792458") has **257** entry **points**
:::

::: {.default-style style="padding-left: 80px;"}
:::

::: {.default-style style="padding-left: 80px;"}
("2.99792458" OR "299792458") has **573,000** entry points
:::

::: {.default-style style="padding-left: 40px;"}
:::

::: {.default-style style="padding-left: 40px;"}
Even if only NASA kept one set of constants, the time to resolve dependencies and references in NASA models would be reduced.  On the Internet many tiny actions such as tracing constants are repeated billions of times. Worse, tiny variations creep in, as people hard code partially remembered values into files, programs and calculations.
:::

::: {.default-style style="padding-left: 40px;"}
:::

::: {.default-style style="padding-left: 40px;"}
A name server looks up the IP address for a name string.  A "constants server" could do the same for fundamental constants, equations, datasets. Not hard for an exascale server, or simple mirrors.  It is the consistency that matters, but not slavish "one size for all".  I recommend finding all the living examples, documenting them, and offering links to standard mirrors.  I think NIST <https://physics.nist.gov/cuu/Constants/index.html> sets a bad example for the whole Internet. Everything requires human eyeballs and typing and clicking. And the results cannot be referenced with a usable value AND links to all the background.
:::

::: {.default-style style="padding-left: 40px;"}
:::

::: {.default-style style="padding-left: 80px;"}
site:GitHub.com "speed of light" has **10,500** entry points
:::

::: {.default-style style="padding-left: 80px;"}
:::

::: {.default-style style="padding-left: 80px;"}
("Coulomb's law" OR "Coulombs law") has **1.01 Million** entry points
:::

::: {.default-style style="padding-left: 80px;"}
:::

::: {.default-style style="padding-left: 80px;"}
site:wikipedia.org "Fourier transform" has **8,490** entry points.  ( Would you consider that "curated"? )
:::

::: {.default-style style="padding-left: 80px;"}
:::

::: {.default-style style="padding-left: 80px;"}
Yes, there are many human languages, programming languages and sites. But once started, it gets easier quickly, reaches an operating point and provides a reference for future developments.
:::

::: {.default-style style="padding-left: 80px;"}
:::

::: {.default-style style="padding-left: 80px;"}
"bose einstein" has **2.31 Million** entry points. Those users are not all working together and many just mention and do not trace or connect.
:::

::: {.default-style style="padding-left: 80px;"}
:::

::: {.default-style style="padding-left: 40px;"}
It would be interesting to look at the use of all constants, equations and values on NASA.gov and all its contractors.  Probably a mess. But I have found that if you just start, and keep at something, it usually gets done.
:::

::: {.default-style style="padding-left: 80px;"}
:::

::: default-style
Richard Collins, The Internet Foundation
:::
