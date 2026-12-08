<p>
  <a href="https://openirl.net">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
      <img src="assets/banner-light.svg" width="100%" alt="OpenIRL: Stream from anywhere. Open to everyone. Professional IRL streaming on the go: simpler, more stable and open to everyone.">
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://openirl.net/setup/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-setup-dark.svg"><img src="assets/button-setup-light.svg" height="44" alt="Set up your relay"></picture></a>&nbsp;
  <a href="https://openirl.net"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-website-dark.svg"><img src="assets/button-website-light.svg" height="44" alt="openirl.net"></picture></a>&nbsp;
  <a href="https://streamelements.com/servusrene/tip"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-tip-dark.svg"><img src="assets/button-tip-light.svg" height="44" alt="Tip on StreamElements"></picture></a>
</p>

<br>

OpenIRL is a toolkit that makes IRL streaming more reliable and easier to get into. It grew out of real IRL streams and our own idea of how a relay for them should work.

At its core is **OpenIRL Relay**. It bonds several mobile connections into one stable video signal and passes it on at sub-second latency, with no transcoding. In the city and out in the country. You run the relay on your own server and manage it in the browser with **OpenIRL Console**. The signal goes into OBS or any other streaming software, and from there you go live on your platform.

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/section-how-dark.svg">
  <img src="assets/section-how-light.svg" width="100%" alt="How it works: From the road to your stream">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/diagram-dark.svg">
  <img src="assets/diagram-light.svg" width="100%" alt="Your encoder (Moblin, IRL Pro or BELABOX) sends over LTE, 5G and WLAN, bonded with SRTLA, to OpenIRL Relay. The relay passes the stream over SRT to OBS, which goes live on your platform. OpenIRL Console manages the relay; NOALBS reads its stats and switches scenes in OBS.">
</picture>

<br><br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/section-features-dark.svg">
  <img src="assets/section-features-light.svg" width="100%" alt="Features: What OpenIRL does">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/features-dark.svg">
  <img src="assets/features-light.svg" width="100%" alt="SRTLA bonding: bonds several mobile connections, a single SRT connection works too. Sub-second latency: no transcoding, the same codec goes in and out. OpenIRL Console: create streams in the browser, copy the URLs or scan a QR code into Moblin or IRL Pro. Stats for NOALBS: bitrate, round-trip time and dropped packets per stream and per connection. Quick setup: one script installs the relay with Docker, with HTTPS even without your own domain. Free to use: stream with it for free, private or commercial, at any scale.">
</picture>

<br><br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/section-code-dark.svg">
  <img src="assets/section-code-light.svg" width="100%" alt="Code: The building blocks">
</picture>

<p><a href="https://github.com/OpenIRL/openirl-relay"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/repo-openirl-relay-dark.svg"><img src="assets/repo-openirl-relay-light.svg" width="50%" alt="openirl-relay: The relay server. Takes your stream in over SRT or bonded SRTLA and passes it on at sub-second latency, with no transcoding."></picture></a><a href="https://github.com/OpenIRL/openirl-console"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/repo-openirl-console-dark.svg"><img src="assets/repo-openirl-console-light.svg" width="50%" alt="openirl-console: The web interface for your relay: create streams, copy keys and URLs, watch live stats and set up Moblin, IRL Pro, BELABOX, OBS and NOALBS."></picture></a></p>
<p><a href="https://github.com/OpenIRL/srt"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/repo-srt-dark.svg"><img src="assets/repo-srt-light.svg" width="50%" alt="srt: Haivision SRT with a built-in SRTLA receiver. The relay uses it to take in bonded streams."></picture></a><picture><source media="(prefers-color-scheme: dark)" srcset="assets/repo-openirl-chat-dark.svg"><img src="assets/repo-openirl-chat-light.svg" width="50%" alt="OpenIRL Chat, an app for iOS and Android, in development and closed source for now: Twitch alerts for IRL streamers. Collects the alerts of all your channels into one queue and plays them back as jingle, speech and an OBS overlay."></picture></p>

| | Repository | Release | Stars |
|---|---|---|---|
| 🛰️ | [**openirl-relay**](https://github.com/OpenIRL/openirl-relay) | <a href="https://github.com/OpenIRL/openirl-relay/releases/latest"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/github/v/release/OpenIRL/openirl-relay?style=flat-square&amp;label=&amp;labelColor=19E3A1&amp;color=19E3A1"><img src="https://img.shields.io/github/v/release/OpenIRL/openirl-relay?style=flat-square&amp;label=&amp;labelColor=007A56&amp;color=007A56" alt="Release"></picture></a> | <a href="https://github.com/OpenIRL/openirl-relay/stargazers"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/github/stars/OpenIRL/openirl-relay?style=flat-square&amp;label=&amp;labelColor=19E3A1&amp;color=19E3A1"><img src="https://img.shields.io/github/stars/OpenIRL/openirl-relay?style=flat-square&amp;label=&amp;labelColor=007A56&amp;color=007A56" alt="Stars"></picture></a> |
| 🖥️ | [**openirl-console**](https://github.com/OpenIRL/openirl-console) | <a href="https://github.com/OpenIRL/openirl-console/releases/latest"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/github/v/release/OpenIRL/openirl-console?style=flat-square&amp;label=&amp;labelColor=19E3A1&amp;color=19E3A1"><img src="https://img.shields.io/github/v/release/OpenIRL/openirl-console?style=flat-square&amp;label=&amp;labelColor=007A56&amp;color=007A56" alt="Release"></picture></a> | <a href="https://github.com/OpenIRL/openirl-console/stargazers"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/github/stars/OpenIRL/openirl-console?style=flat-square&amp;label=&amp;labelColor=19E3A1&amp;color=19E3A1"><img src="https://img.shields.io/github/stars/OpenIRL/openirl-console?style=flat-square&amp;label=&amp;labelColor=007A56&amp;color=007A56" alt="Stars"></picture></a> |
| 🔗 | [**srt**](https://github.com/OpenIRL/srt) | fork of [Haivision/srt](https://github.com/Haivision/srt) | <a href="https://github.com/OpenIRL/srt/stargazers"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/github/stars/OpenIRL/srt?style=flat-square&amp;label=&amp;labelColor=19E3A1&amp;color=19E3A1"><img src="https://img.shields.io/github/stars/OpenIRL/srt?style=flat-square&amp;label=&amp;labelColor=007A56&amp;color=007A56" alt="Stars"></picture></a> |
| 📱 | **OpenIRL Chat** | in development | closed source for now |

> [!NOTE]
> **OpenIRL Chat** is our app for IRL streamers on iOS and Android. It is still in development and closed source for now, so there is no public repository yet. Watch this page or [openirl.net](https://openirl.net) for news.

<details>
<summary><b>Coming from srtla-receiver or SRT Live Server?</b></summary>
<br>

OpenIRL Relay replaces the older stack. The repositories below are archived and no longer maintained:

- [`srtla-receiver`](https://github.com/OpenIRL/openirl-relay) has become **openirl-relay**. One command imports your stream keys, and your encoders keep them: see the [migration guide](https://openirl.net/setup/#migrate).
- [`srt-live-server`](https://github.com/OpenIRL/srt-live-server): superseded by OpenIRL Relay.
- [`sls-management-ui`](https://github.com/OpenIRL/sls-management-ui): superseded by OpenIRL Console.

</details>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/section-start-dark.svg">
  <img src="assets/section-start-light.svg" width="100%" alt="Quick start: Your own relay in one command">
</picture>

You need an **x86-64 Linux server** with a public IP and **Docker**. A domain is optional.

```sh
curl -Lso relay.sh https://raw.githubusercontent.com/OpenIRL/openirl-relay/refs/heads/main/relay.sh
chmod 700 relay.sh
./relay.sh install
```

The installer sets up the relay, OpenIRL Console and HTTPS, and prints your URLs at the end. Then open Console, add a stream and send to it from Moblin, IRL Pro or BELABOX. The [setup guide](https://openirl.net/setup/) walks you through ports, encoder settings, OBS and NOALBS.

<sub>**License:** OpenIRL Relay is source available under PolyForm Perimeter 1.0.1. Stream with it for free, private or commercial, at any scale. Offering it to others as a competing relay or hosting service needs a commercial license. Details in [LICENSING.md](https://github.com/OpenIRL/openirl-relay/blob/main/LICENSING.md).</sub>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/section-support-dark.svg">
  <img src="assets/section-support-light.svg" width="100%" alt="Support: Keep OpenIRL on air.">
</picture>

OpenIRL is free to use. If it keeps your stream alive, you can support its development with a tip. Every tip helps, and so does a ⭐ on [openirl-relay](https://github.com/OpenIRL/openirl-relay).

<p>
  <a href="https://streamelements.com/servusrene/tip"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-tip-dark.svg"><img src="assets/button-tip-light.svg" height="44" alt="Tip on StreamElements"></picture></a>
  <!-- Enable once GitHub Sponsors for the OpenIRL organization is live:
  &nbsp;<a href="https://github.com/sponsors/OpenIRL"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-sponsor-dark.svg"><img src="assets/button-sponsor-light.svg" height="44" alt="Sponsor on GitHub"></picture></a>
  -->
</p>

<br>

<a href="https://github.com/OpenIRL/openirl-relay/issues/new/choose">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/cta-dark.svg">
    <img src="assets/cta-light.svg" width="100%" alt="Get involved. OpenIRL lives on its community. Bug report, feature request or pull request: every contribution counts. Open an issue.">
  </picture>
</a>

- 🐛 **Found a bug?** Open an issue in [openirl-relay](https://github.com/OpenIRL/openirl-relay/issues) or [openirl-console](https://github.com/OpenIRL/openirl-console/issues).
- 🛠️ **Want to contribute?** Read the [contributing guide](https://github.com/OpenIRL/openirl-relay/blob/main/CONTRIBUTING.md) first.
- 🔒 **Security issue?** Please report it privately, as described in [SECURITY.md](https://github.com/OpenIRL/openirl-relay/blob/main/SECURITY.md).

<br>

<p align="center">
  <a href="https://openirl.net">openirl.net</a> · <a href="https://openirl.net/setup/">Setup guide</a> · <a href="https://github.com/OpenIRL/openirl-relay">Relay</a> · <a href="https://github.com/OpenIRL/openirl-console">Console</a>
  <br>
  <sub>OpenIRL is a project of sr digital / servusrene.</sub>
</p>
