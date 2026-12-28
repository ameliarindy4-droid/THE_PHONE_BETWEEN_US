# CHARACTER LAYER & RIGGING PLAN — THE PHONE BETWEEN US

**Project ID:** PRJ-2025-001  
**Status:** PROPOSED (creative — pending user approval)  
**Created:** 2026-12-26  

---

## 1. Source Assets

| Character | File | Dimensions | Format | Size |
|-----------|------|------------|--------|------|
| CHAR-001 Arsen | `02_CHARACTERS/CHAR-001_ARSEN_KHAYDEN/01_MASTER_REFERENCE/Ash-Gray Executive Character Reference Board.png` | 1217×1293 | PNG RGB24 | 2.32MB |
| CHAR-002 Elara | `02_CHARACTERS/CHAR-002_ELARA_VALENCIA/02_CHARACTER_SHEETS/Elegant Aristocratic Lady Character Sheet.png` | 1254×1254 | PNG RGB24 | 2.93MB |

**IMPORTANT:** These are flat PNG reference boards, NOT layered character rigs. No layer separation exists. Character segmentation must be performed before animation.

---

## 2. Layer Separation Plan (PROPOSED)

### CHAR-001 (Arsen) — Ash-Gray Executive

| Layer | Description | Z-Order | Animation Capability |
|-------|-------------|---------|---------------------|
| BG | Background (living room) | 0 | Static / parallax |
| ARSEN_BODY | Torso, arms, legs | 10 | Body sway, posture shift |
| ARSEN_HEAD | Head, neck | 20 | Head turn, nod, tilt |
| ARSEN_HAIR | Hair (ash-gray) | 25 | Hair physics (subtle) |
| ARSEN_FACE_BASE | Face skin, ears | 30 | Static (with expression overlays) |
| ARSEN_EYES | Eyes, pupils, brows | 35 | Blink, gaze direction, emotion |
| ARSEN_MOUTH | Mouth, lips | 40 | Lip-sync (viseme-based) |
| ARSEN_HANDS | Hands, fingers | 45 | Gesture, pointing, open/close |
| ARSEN_CLOTHING | Suit, shirt, tie | 50 | Cloth follow (subtle) |
| PROP_PHONE | Smartphone | 55 | Hold, place on table |
| FG | Foreground elements | 60 | Depth of field |

### CHAR-002 (Elara) — Elegant Aristocratic Lady

| Layer | Description | Z-Order | Animation Capability |
|-------|-------------|---------|---------------------|
| BG | Background (shared) | 0 | Static / parallax |
| ELARA_BODY | Torso, arms, legs | 10 | Body sway, posture |
| ELARA_HEAD | Head, neck | 20 | Head turn, tilt |
| ELARA_HAIR | Hair | 25 | Hair physics (subtle) |
| ELARA_FACE_BASE | Face skin | 30 | Static (with expression overlays) |
| ELARA_EYES | Eyes, pupils, brows | 35 | Blink, gaze, emotion |
| ELARA_MOUTH | Mouth, lips | 40 | Lip-sync (viseme-based) |
| ELARA_HANDS | Hands, fingers | 45 | Phone hold, gesture |
| ELARA_CLOTHING | Dress/gown | 50 | Cloth follow (subtle) |
| PROP_PHONE | Smartphone | 55 | Hold, place on table |
| FG | Foreground elements | 60 | Depth of field |

---

## 3. Facial Expression Specification

### Arsen (CHAR-001) Expressions

| Expression ID | Name | Description | Trigger Lines |
|---------------|------|-------------|---------------|
| EXP-ARSEN-01 | Excited | Wide eyes, raised brows, open smile, slight head tilt | 1-01, 1-03 |
| EXP-ARSEN-02 | Disappointed | Eyes dimmed, slight frown, head slightly down | 1-05 (excluded from POC) |
| EXP-ARSEN-03 | Soft/Concerned | Gentle eyes, slight smile fading | After Elara's flat response |
| EXP-ARSEN-04 | Warm | Genuine smile, relaxed eyes | Scene 7 (not in POC) |

### Elara (CHAR-002) Expressions

| Expression ID | Name | Description | Trigger Lines |
|---------------|------|-------------|---------------|
| EXP-ELARA-01 | Distracted | Eyes downcast toward phone, neutral mouth, relaxed brows | 1-02 |
| EXP-ELARA-02 | Neutral/Automatic | Brief glance up, flat smile, half-lidded eyes | 1-04 |
| EXP-ELARA-03 | Confused | Slight brow furrow, head tilt | Scene 3 (not in POC) |
| EXP-ELARA-04 | Warm | Genuine attention, direct eye contact | Scene 7 (not in POC) |

---

## 4. Mouth Phoneme Specification (Viseme Set)

For lip-sync, the following viseme set is defined (Indonesian phonemes):

| Viseme ID | Mouth Shape | Example Sounds | Indonesian Examples |
|-----------|-------------|----------------|---------------------|
| V-00 | Closed | m, b, p | "m", "b", "p" |
| V-01 | Slightly open | t, d, n, l | "t", "d", "n" |
| V-02 | Open (mid) | a, e | "a", "e" |
| V-03 | Rounded | o, u | "o", "u" |
| V-04 | Wide | i, y | "i", "y" |
| V-05 | Fricative | f, v, s, z | "f", "s" |
| V-06 | Rest | (silence) | — |

**Mapping rule:** Each dialogue line must be broken into phoneme segments with timing. This requires audio segmentation and phoneme extraction.

**Status:** NOT IMPLEMENTED — requires audio segmentation tool and phoneme alignment.

---

## 5. Pose and Gesture Specification

### Arsen Poses (POC-relevant)

| Pose ID | Name | Description | Frame Range |
|---------|------|-------------|-------------|
| POSE-ARSEN-01 | Seated talking | Seated on sofa, torso slightly forward, hands gesturing | F0–F240 |
| POSE-ARSEN-02 | Hand gesture (open) | Right hand open, palm up, emphasizing point | F60–F96 (during "proyektornya mati") |
| POSE-ARSEN-03 | Hand gesture (emphasis) | Both hands slightly raised | F120–F192 (during "terbaik hari ini") |

### Elara Poses (POC-relevant)

| Pose ID | Name | Description | Frame Range |
|---------|------|-------------|-------------|
| POSE-ELARA-01 | Seated phone | Seated on sofa, phone in both hands, looking down | F0–F240 |
| POSE-ELARA-02 | Brief glance up | Head tilts slightly up, eyes toward Arsen | F192–F216 (during "Hm. Bagus, bagus.") |
| POSE-ELARA-03 | Return to phone | Head returns down, eyes to phone | F216–F240 |

---

## 6. Rigging Structure (PROPOSED)

### Bone Hierarchy (per character)

```
Root
├── Pelvis
│   ├── Spine (1-3)
│   │   ├── Chest
│   │   │   ├── Neck
│   │   │   │   └── Head
│   │   │   │       ├── Jaw (for mouth open)
│   │   │   │       ├── LeftEye
│   │   │   │       ├── RightEye
│   │   │   │       ├── LeftBrow
│   │   │   │       └── RightBrow
│   │   │   ├── LeftShoulder
│   │   │   │   └── LeftArm
│   │   │   │       └── LeftHand
│   │   │   └── RightShoulder
│   │   │       └── RightArm
│   │   │           └── RightHand
│   └── LeftLeg / RightLeg (not animated in POC)
```

**Status:** NOT IMPLEMENTED — requires rigging software (Blender, Live2D, or Spine). No rigging tool is currently installed or verified.

---

## 7. Character Consistency Checklist

- [ ] Face identity matches reference PNG (ash-gray hair, executive attire for Arsen)
- [ ] Face identity matches reference PNG (elegant, aristocratic features for Elara)
- [ ] Costume consistent with scene context (living room, evening)
- [ ] Hair color and style consistent
- [ ] Eye color consistent
- [ ] Body proportions consistent across shots
- [ ] Expression transitions are smooth (no popping)
- [ ] No identity drift between frames

---

## 8. Blocking Issues

1. **No layer separation exists.** The PNG files are flat reference boards. Manual or automated segmentation is required.
2. **No rigging tool installed.** Blender, Live2D, and Spine are not verified on this system.
3. **No animation rendering tool configured.** FFmpeg is available for video encoding but not for frame generation from rigged characters.
4. **No AI animation pipeline configured.** ComfyUI workflows directory is empty.

**Conclusion:** Character animation cannot be produced with current tools. The POC must use an alternative approach (see PRODUCTION_SPRINT_REPORT.md).