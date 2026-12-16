---
title: "Simulating other displays"
slug: "z4XpAjTo9PiVfNC2AXfEXp7"
source_url: "https://notes.andymatuschak.org/z4XpAjTo9PiVfNC2AXfEXp7"
fetched_at: "2026-12-16T10:46:00Z"
---

# Simulating other displays

I use an LG UltraFine 5K (2560x1440 @2x, 218 DPI). When I’m not careful, this leads me to produce unrealistic designs using way too much space.

I can simulate more typical screens, though.

A pixel on my display is 0.117mm; at 2x, a logical pixel is 0.234mm.
A pixel on a 2021 rMBP (254 DPI) is 0.1mm; a logical pixel is 0.2mm. So to simulate a rMBP display, I should scale to 85%.

The pre-2021 13” MacBook Pro is 227DPI, with native resolution of 2560x1600, but the default configuration uses a 1.78x interface scale.

*   (new default) 1440x900; logical pixels 0.199mm; simulate on LG @85%
*   (previous default) 1280x800: 144% scale; logical pixels 0.224mm; simulate on LG @96%

iPad Pro is slightly higher resolution than the new rMBPs. To simulate it on my LG, I should scale to 83%.

| Display                  | Resolution | Logical resolution | PPI | Pixel size (mm) |
| ------------------------ | ---------- | ------------------ | --- | --------------- |
| 2021 M1 MacBook Pro 16"  | 3456x2234  | 1728x1117          | 254 | 0.100           |
| 2021 M1 MacBook Pro 14"  | 3024x1964  | 1512x982           | 254 | 0.100           |
| LG UltraFine 5K          | 5120x2880  | 2560x1440          | 218 | 0.117           |
| Apple Pro Display XDR    | 6016x3384  | 3008x1692          | 218 | 0.117           |
| iPad Pro 12.9”           | 2732x2048  | 1366x1024          | 264 | 0.096           |
| Dell U2718Q              | 3840x2160  | 1920x1080          | 163 | 0.155           |
| 2019 MacBook Pro 13"     | 2560x1600  | 1440x900           | 227 | 0.112           |
| Apple LED Cinema Display | 2560x1440  | 2560x1440          | 109 | 0.234           |




