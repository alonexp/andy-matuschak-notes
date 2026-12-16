---
title: "Rachatasumrit, N., Bragg, J., Zhang, A. X., & Weld, D. S. (2022). CiteRead: Integrating Localized Citation Contexts into Scientific Paper Reading. Proceedings of the 27th International Conference on Intelligent User Interfaces, 707–719"
slug: "z4kayGbfikK87vCDdevq5a5"
source_url: "https://notes.andymatuschak.org/z4kayGbfikK87vCDdevq5a5"
fetched_at: "2026-12-16T10:46:07Z"
---

# Rachatasumrit, N., Bragg, J., Zhang, A. X., & Weld, D. S. (2022). CiteRead: Integrating Localized Citation Contexts into Scientific Paper Reading. Proceedings of the 27th International Conference on Intelligent User Interfaces, 707–719

<https://doi.org/10.1145/3490099.3511162>

An [[z8DRL5y5vMuXA98uro9KeZ3:::Augmented reading]] interface for showing *forward* citations—i.e. papers which cite the present paper—as well as papers cited by this paper. What’s interesting about their approach is that they attempt to localize the “citance” (citing sentence): that is, to figure out what region of the present paper is being pointed to by the citing paper. If the model is confident enough, it’ll localize to a particular sentence; otherwise, to the nearest section header. Then the forward citation is displayed in the margins at that location. On click, a user can view information about the citing paper, the “citance”, the surrounding paragraph, the abstract, etc.

For an interface which elaborates traditional “reverse” inline citations, see also [[zGKvhgZ4hFNqMyzaEo2Gtvj:::Chang et al. - 2023 - CiteSee]].

Implemented into [[z67ymwJHKF1vpnH5QYELvhc:::Semantic Reader]] (using [[z91LGyZrzQLmANq92jrcxL5:::PaperCraft]]? not sure)

![](BearImages/1E61553B-A13D-4200-A2A7-2432469173FE/image.png)




