---
title: "“Skinning” sites for users, not editors and developers – Wikipedia, Chrome, WordPress"
date: "2021-05-08T11:27:07"
date_gmt: "2021-05-08T11:27:07"
modified: "2021-05-08T11:45:54"
modified_gmt: "2021-05-08T11:45:54"
slug: "skinning-wikipedia-for-users-not-editors-and-developers"
original_url: "https://theinternetfoundation.net/?p=1269"
wp_type: post
wp_id: 1269
author: "Richard K Collins"
status: "publish"
categories:
  - "Internet efficiency"
tags: []
comment_status: "open"
original_html_body: "1269-skinning-wikipedia-for-users-not-editors-and-developers.html"
exact_body: "the published HTML body is kept unchanged in 1269-skinning-wikipedia-for-users-not-editors-and-developers.html and repeated verbatim below"
---

# “Skinning” sites for users, not editors and developers – Wikipedia, Chrome, WordPress

## Published body (exact HTML as returned by the WordPress REST API, interface markup included)

```html
<p>Ben,</p>
<p>Wikipedia exposes all the management tools and &#8220;stuff&#8221; that the editors need.  &#8220;Everyone is going to edit and contribute knowledge&#8221;. But as a practical matter, most people just read the pages. And most editors only edit far fewer than they read.  So no need to have those extra tools and things &#8211; distracting, using up screen space, taking up download time, using client space and resources.  What is the carbon footprint of that one &#8220;policy&#8221; for the world? What is the minimum needed to share that knowledge in clear form?</p>
<p>Here is  sketch of my first attempt to make a content script for wikipedia &#8220;skin&#8221;.  I am going to change it to make a div covering the whole screen, put it over the other stuff.  I have no way to just turn off all the extras. Same for Chrome browser.  Most of its weight is programmer development tools that should be on my computer, completely separate from my everyday browsing except when I attach the tools to browser sessions.</p>
<p><span style="color: #0000ff;"><span style="color: #000000;">Can I</span></span> <strong><span style="color: #0000ff;">attach files and notes to a topic or item on WordPress?</span></strong>  I could have a panel for Attachments and minimize (but have available by icon with hoverbox on the upper left) the header, left panel, right panels that I seldom use.  Only bring them back when I need them.  Then I would have the screen for MY needs and project, not what WP programmers give me that suits their purposes or &#8220;good enough for those &#8220;users&#8221;&#8221;.</p>
<p>It is a great simplification for the Internet, and clarifies the roles of programmers in society. They should be helpers and facilitators, not put their needs over others.</p>
<p>//===========================================================<br />
// Skin_Wikipedia<br />
//===========================================================<br />
function Skin_Wikipedia()<br />
{<br />
Hide(&#8216;mw-page-base&#8217;);<br />
Hide(&#8216;mw-data-after-content&#8217;);<br />
// Hide(&#8216;Content&#8217;);<br />
Hide(&#8216;firstHeading&#8217;);<br />
Hide(&#8216;siteNotice&#8217;);<br />
Hide(&#8216;mw-head&#8217;);<br />
Hide(&#8216;footer&#8217;);<br />
Hide(&#8216;mw-panel&#8217;);<br />
Hide(&#8216;siteSub&#8217;);<br />
// Hide(&#8216;p-navigation&#8217;);<br />
// Hide(&#8216;p-interaction&#8217;);<br />
// Hide(&#8216;p-tb&#8217;);<br />
// Hide(&#8216;p-lang&#8217;);</p>
<p>var C = document.getElementById(&#8216;bodyContent&#8217;);<br />
var S = C.style;<br />
S.position = &#8216;absolute&#8217;;<br />
S.top = &#8217;20px&#8217;;<br />
S.left = &#8217;50px&#8217;;<br />
S.width = &#8216;100%&#8217;;<br />
S.height = &#8216;100%&#8217;;<br />
return;</p>
<p>function Hide(Id)<br />
{<br />
var A = document.getElementById(Id);<br />
A.parentElement.removeChild(A);<br />
}<br />
}</p>
```

## Markdown reading copy (derived by pandoc; not exact, see the HTML body above)

Ben,

Wikipedia exposes all the management tools and "stuff" that the editors need.  "Everyone is going to edit and contribute knowledge". But as a practical matter, most people just read the pages. And most editors only edit far fewer than they read.  So no need to have those extra tools and things -- distracting, using up screen space, taking up download time, using client space and resources.  What is the carbon footprint of that one "policy" for the world? What is the minimum needed to share that knowledge in clear form?

Here is  sketch of my first attempt to make a content script for wikipedia "skin".  I am going to change it to make a div covering the whole screen, put it over the other stuff.  I have no way to just turn off all the extras. Same for Chrome browser.  Most of its weight is programmer development tools that should be on my computer, completely separate from my everyday browsing except when I attach the tools to browser sessions.

[[Can I]{style="color: #000000;"}]{style="color: #0000ff;"} **[attach files and notes to a topic or item on WordPress?]{style="color: #0000ff;"}**  I could have a panel for Attachments and minimize (but have available by icon with hoverbox on the upper left) the header, left panel, right panels that I seldom use.  Only bring them back when I need them.  Then I would have the screen for MY needs and project, not what WP programmers give me that suits their purposes or "good enough for those "users"".

It is a great simplification for the Internet, and clarifies the roles of programmers in society. They should be helpers and facilitators, not put their needs over others.

//===========================================================\
// Skin_Wikipedia\
//===========================================================\
function Skin_Wikipedia()\
{\
Hide('mw-page-base');\
Hide('mw-data-after-content');\
// Hide('Content');\
Hide('firstHeading');\
Hide('siteNotice');\
Hide('mw-head');\
Hide('footer');\
Hide('mw-panel');\
Hide('siteSub');\
// Hide('p-navigation');\
// Hide('p-interaction');\
// Hide('p-tb');\
// Hide('p-lang');

var C = document.getElementById('bodyContent');\
var S = C.style;\
S.position = 'absolute';\
S.top = '20px';\
S.left = '50px';\
S.width = '100%';\
S.height = '100%';\
return;

function Hide(Id)\
{\
var A = document.getElementById(Id);\
A.parentElement.removeChild(A);\
}\
}
