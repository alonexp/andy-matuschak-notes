---
title: "Cross-site interactive embedded widgets"
slug: "z6WUkXzWFM1LqeM8jXcuqer"
source_url: "https://notes.andymatuschak.org/z6WUkXzWFM1LqeM8jXcuqer"
fetched_at: "2026-12-16T10:46:54Z"
---

# Cross-site interactive embedded widgets

One challenge in developing [[zDRdgSZguFsSj49gtbf1dJg:::Orbit]] has been designing a prompt interface which can be embedded into a wide variety of publications. The design must avoid conflicting radically with the host web page, but it also must clearly relate to this separate “Orbit” place you’ll go to do your reviews. Let’s examine some prior art.

## Media widgets

### YouTube

![](BearImages/2C9B5D52-7C95-441D-995C-68EEEDD69F63/C5C8C297-8443-4ADE-917C-F31B3822AA51.png)

YouTube keeps its interface quite minimal until you interact with it. That helps its integration into the host web page: it “reads” more like an image.

### Vimeo

![](BearImages/2C9B5D52-7C95-441D-995C-68EEEDD69F63/BFC79102-4A62-42F9-B639-4C8C203E5578.png)

Vimeo keeps text out of its interface, so it doesn’t have to worry about aligning with the host’s text styling. It “reads” as an image with some extra floating administrivia.

### SlideShare

![](BearImages/2C9B5D52-7C95-441D-995C-68EEEDD69F63/A62EE297-FB9F-40C1-AEBF-FE2681F4FCC6.png)

They basically use the design language of videos. It’s not at all trying to blend into the host web page. It’s pretty heavy, feels like a significant departure.

### CodePen

![](BearImages/2C9B5D52-7C95-441D-995C-68EEEDD69F63/CF38136C-BC08-40C1-BE66-282304097716.png)
Really looks like a mess! 

## Social media embeds

### Twitter

![](BearImages/2C9B5D52-7C95-441D-995C-68EEEDD69F63/8E9C9C1D-1D92-4060-873F-B20C2C46AAD7.png)

This is a more challenging element to integrate with the host’s styling. A few things help Twitter out here:

*   the art direction’s trying hard not to stand out: their use of Helvetica Neue, a typical interface blue, and simple grays all read as “default interface styling.” Web sites which are themselves set in geometric sans serifs may actually look basically identical to the tweet.
*   there are no text-labeled buttons, so they don’t need a strong style to distinguish those elements from non-interactive text
*   for that matter, there are no important calls-to-action at all, so they don’t bother indicating what’s interactive.

Twitter doesn’t offer any APIs to customize the display (other than for a dark mode). For the most part, they don’t need to. Though it does look a bit off on a web site with a colored background, since its background is white.

### Facebook

![](BearImages/2C9B5D52-7C95-441D-995C-68EEEDD69F63/6B397818-7318-4867-9296-117D19538308.png)

Honestly, this barely reads as Facebook to me. It could be any platform. They use many of the same techniques as Twitter, keeping the platform elements quite subdued and emphasizing the embedded content.

It’s interesting that their interactive elements are grayscale. But they’re not strong calls to action, and it’s obvious what to do. They’re also relying on people having already visited the Facebook web site.

### Instagram

![](BearImages/2C9B5D52-7C95-441D-995C-68EEEDD69F63/ECC270F3-281E-4E9D-89A8-3A98CCF01D2B.png)

Same as with the others, the art direction is extremely subdued. Very little about this says “Instagram” to me, except insofar as the design echoes what’s in their app. The buttons are monochrome outlines with no particular personality—clearly not important. The only strong call to action is “View Profile,” which is a bit surprising to me: if I embed an Instagram post, do I want to draw so much attention to the profile of the author?




