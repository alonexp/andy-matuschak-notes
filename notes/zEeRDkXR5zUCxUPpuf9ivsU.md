---
title: "Maintaining ShipHub"
slug: "zEeRDkXR5zUCxUPpuf9ivsU"
source_url: "https://notes.andymatuschak.org/zEeRDkXR5zUCxUPpuf9ivsU"
fetched_at: "2026-12-16T10:51:18Z"
---

# Maintaining ShipHub

## Restarting ShipHub

1.  Start the storage emulator
2.  Start the compute emulator
3.  Make a request to /orleans/test (this will start the webapp)

If it fails to start, it might be because the Azure Storage emulator’s local storage has filled up with silly diagnostic logs, which it did for me after about 8 months. Delete the AzureStorageEmulator db files in the user’s home directory.




