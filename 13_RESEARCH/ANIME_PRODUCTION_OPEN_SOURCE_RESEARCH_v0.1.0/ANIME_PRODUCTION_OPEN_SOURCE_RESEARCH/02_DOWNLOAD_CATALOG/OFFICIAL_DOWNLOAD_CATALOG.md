# Official download catalog
Snapshot: 25 December 2026. Target: Windows x64, pending hardware audit.

| Project | Official download/source | Proposed role | Preliminary decision |
|---|---|---|---|
| Blender | https://www.blender.org/download/ | Grease Pencil, camera, environment, compositor, Python automation | Core candidate. Evaluate LTS before latest stable. |
| Blender 5.2 LTS | https://www.blender.org/releases/5-2/ | Conservative production baseline | Preferred compatibility-test baseline; verify current patch at install time. |
| OpenToonz | https://opentoonz.github.io/ | 2D drawn/cel animation | Core candidate. Use official source only; avoid nightly builds for production. |
| OpenToonz releases | https://github.com/opentoonz/opentoonz/releases | Stable release archive | Stable 1.8.0 listed; verify at installation time. |
| Synfig Studio | https://www.synfig.org/download-stable/ | Vector/cut-out animation, bones, tweening | Optional. Prototype before making it mandatory. GPL-3.0. |
| Krita | https://krita.org/en/download/ | Character art, layer separation, painted frames | Supporting tool. Official page reports 4 GB minimum and 16 GB recommended; 6 GB machine needs lightweight use. |
| FFmpeg | https://ffmpeg.org/download.html | Encoding, muxing, filters | Core candidate. Official site provides source and links to Windows builds. |
| FFmpeg legal | https://ffmpeg.org/legal.html | License compliance | Mandatory. LGPL 2.1+ baseline; optional GPL components can change obligations. Record exact build. |
| Agent Skills spec | https://agentskills.io/specification | Portable skill format | Mandatory reference and validation target. |
| Agent Skills repository | https://github.com/agentskills/agentskills | Specification and examples | Mandatory reference; check individual file licenses before copying. |
| Claude Code skills docs | https://code.claude.com/docs/en/skills | Skill loading and invocation | Mandatory platform reference. |
| Claude Code features docs | https://code.claude.com/docs/en/features-overview | Skills, hooks, subagents, MCP | Mandatory architecture reference. |
| Rhubarb Lip Sync | https://github.com/DanielSWolf/rhubarb-lip-sync | Automatic mouth-cue generation | Research only. Verify release, license, binary provenance, and Indonesian-language accuracy. |
| AYON | https://github.com/ynput/ayon | Asset publishing and DCC pipeline | Defer; assess operational overhead. |
| Kitsu | https://github.com/cgwire/kitsu | Production tracking/review | Defer; AGPL-3.0 and server administration require review. |
| OpenCue | https://github.com/AcademySoftwareFoundation/OpenCue | Distributed render scheduling | Defer; too much infrastructure for a single 6 GB RAM workstation initially. |

## Download safety
- Download only from official project sites or linked official repositories.
- Prefer stable/LTS builds over nightly or experimental versions.
- Verify signatures or SHA-256 checksums when published.
- Record version, URL, size, checksum, download date, and license.
- Do not let a skill silently download or execute installers.
- Do not redistribute third-party installers in the skill ZIP without license review.
