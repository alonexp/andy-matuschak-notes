---
title: "Project: open-sourcing Orbit"
slug: "zFcWcU1cNcBFCbsNFMTNMwa"
source_url: "https://notes.andymatuschak.org/zFcWcU1cNcBFCbsNFMTNMwa"
fetched_at: "2026-12-16T10:51:51Z"
---

# Project: open-sourcing Orbit

## TODO

*   [x] Add licensing information (see below)
*   [x] Choose and add CLA
    *   Rich Hickey’s CLA looks appropriate: [Adobe Sign, an Adobe Document Cloud Solution](https://secure.na1.echosign.com/public/hostedForm?formid=95YMDL576B336E)
    *   [This project](https://github.com/cla-assistant/cla-assistant) automates CLAs for contributors
*   [x] Add contributor notes
    *   this is a research project
    *   “Clojure’s direction is determined by Rich Hickey and the core team. This process is open to input and visible in issues and commits, but not explicitly driven by the community.”
    *   filing issues: feature requests broadly not welcome; high-signal bug reports welcome; no support offered
*   [ ] Write real terms of service
*   [ ] Consider adding a code of conduct
*   [ ] Add trademark notes
    *   [Model Trademark Guidelines - Model Trademark Guidelines](http://modeltrademarkguidelines.org/index.php/Model_Trademark_Guidelines)

## License

I spent a while this morning looking into open-source license considerations. I’d like to encourage contribution and to [[z7CtebFL3VG3KbLbr6xQbWp:::Commoditize your complement]] (w.r.t. any commercial SRS SAAS “competitors”). But I’d also like to leave the door open for revenue through some SAAS-ish thing of my own someday, if that ever becomes relevant.

I think my solution will be to license the libraries under Apache and the app/server under the [[zMCZwtjWkzF7oFAr22nQ8r7:::Affero General Public License]] as well as the [[zAfURhpTyALiTNePRPpyTxY:::Business Software License]] (devolving into an Apache license). Binary distributions will be published with a proprietary license, so that people at organizations like Google can use without fear.




