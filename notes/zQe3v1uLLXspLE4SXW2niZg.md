---
title: "React Native"
slug: "zQe3v1uLLXspLE4SXW2niZg"
source_url: "https://notes.andymatuschak.org/zQe3v1uLLXspLE4SXW2niZg"
fetched_at: "2026-12-16T10:56:38Z"
---

# React Native

React Native is a toolchain for writing applications (mobile, desktop) using React and Javascript / Typescript.

Given its unusual deployment environment, it has many odd proclivities:

*   The execution environment isn’t the browser, and it isn’t Node: it’s JavascriptCore (or an equivalent on Android), which is roughly a subset of both platforms’ APIs.
*   It’s possible to write native platform code (i.e. in Swift for iOS/Mac and Java for Android) and access it from Javascript. The bridge is pretty slow, but there’s a new “JSI” interface which avoids marshaling altogether and allows you to write C++ platform code shared across both platforms.
*   Client Javascript code executes on its own thread, separate from UIKit’s main thread or from those native modules. This substantially improves base-case responsiveness.

## Limitations

There are many, of course. Collecting some insidious ones here:

*   There’s no built-in way to split client Javascript code into multiple threads
    *   This presents significant challenges to data processing.
*   The only text editing control available is a simpler equivalent of `UITextInput`. There’s nothing like `UITextView`; implementing a rich text editor is out of the question.
*   No keyboard events are exposed, either at a low level or for bridging to accelerators (i.e. `UIKeyCommand`).
*   Working with binary data is quite difficult:
    *   The original “Native Modules” bridge doesn’t support marshaling binary data (you have to serialize to/from base64)
    *   The JSI bridge can transport `ArrayBuffer`, but doesn’t support “external” buffers, so bringing binary data into JS-land requires a copy.
    *   This limitation is reflected in the API surface; e.g. `Blob.arrayBuffer()` is unimplemented; `FileReader.readAsArrayBuffer()` is unimplemented; etc. Worse, one can’t readily find this out without running into the “unimplemented!” errors at runtime.
*   If you use JSI, you can’t use the Chrome-based debugger (since it’s hosted in a browser), but you can use [Flipper](https://fbflipper.com).

## Running macOS apps via Catalyst

*   The builtin `Button` component is completely custom, so it doesn’t end up rendering a standard AppKit pushbutton.

## Resources

*   JSI
    *   [React Native JSI: Part 1 - Getting Started - Notesnook](https://blog.notesnook.com/getting-started-react-native-jsi/)
    *   [React Native JSI: Part 2 - Converting Native Modules to JSI Modules - Notesnook](https://blog.notesnook.com/convert-native-modules-to-react-native-jsi-modules/)




