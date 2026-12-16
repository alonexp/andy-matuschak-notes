---
title: "OpenID Connect"
slug: "zQaxUuhrUEnb54fA6fVvTfV"
source_url: "https://notes.andymatuschak.org/zQaxUuhrUEnb54fA6fVvTfV"
fetched_at: "2026-12-16T10:56:31Z"
---

# OpenID Connect

Spec: [Final: OpenID Connect Core 1.0 incorporating errata set 1](https://openid.net/specs/openid-connect-core-1_0.html)

OpenID Connect offers a way to authenticate users based on their authorization to third-party Authentication Servers (also called {OpenID Providers}). The client trying to authenticate is called the {Relying Party}. Note that this phrase denotes “your app,” which is treated distinctly from the User Agent (i.e. a user’s browser). [☉](orbit://task/SwidGSydW3umhDxx6TfCBQ)

It’s built on top of OAuth, which is a mechanism which allows users to authorize applications to access to their private resources stored in a provider service.

You can use OAuth to {get access to a user’s Google data}, but you can’t use OAuth to {allow the user to login to *your application* via their Google credentials}. OAuth is about {authorization}; OpenID Connect is about {authentication}. [☉](orbit://task/A-qZ0ktuV02M66b_8Up-gQ)

## Relying Parties must authenticate themselves to OpenID Providers

It’s not just the users doing the authentication: your service must prove *its* identity when communicating with the OpenID Provider’s server.

Clients register themselves with an OpenID Provider, pre-defining the redirection URIs they’ll use during authentication. They may also include a variety of other metadata, including user-facing branding info, encryption keys, restricted claim sets, etc. After registering, a client will get a unique  `client_id`  and a `client_secret` it can use to sign its requests.

If you have a web application and native applications, you’ll likely register them as separate clients to the OpenID Provider, with different redirect URIs and restriction lists.

---




