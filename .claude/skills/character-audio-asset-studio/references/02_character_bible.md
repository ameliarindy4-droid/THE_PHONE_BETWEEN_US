# Character Bible specification

One canonical record per `CHAR-ID`.

## Identity block
Name, aliases, age as fictional canon, role, pronouns if supplied, personality, motivation, relationships, story arc, and approved description.

## Visual identity lock
Silhouette, body proportions, face geometry, eye shape/color, hair shape/color/length, skin palette, distinguishing marks, costume layers, accessories, footwear, and owned props. For each field record source, status (`observed`, `user_confirmed`, `proposed`), and allowed variation.

## Reference coverage
Link front/three-quarter/side/back turnarounds, face close-ups, expression sheet, pose sheet, costume variants, and prop sheets. Record unavailable angles rather than hallucinating them.

## Acting library
Expression IDs include trigger, intensity, facial muscles/features, gaze, head position, and transition. Pose IDs include center of gravity, balance, hand placement, body line, and silhouette.

## Deformation limits
Define acceptable squash/stretch, facial exaggeration, hair movement, costume deformation, and proportions. Preserve identity across views, lighting, and motion.

## Versions and relationships
Costume, age, injury, disguise, and timeline variants get distinct version IDs. Record relationship and prop ownership. Link voice ID but do not infer voice from appearance.

## Lock protocol
`draft → review → approved → locked`. Any change to locked identity requires user approval and impact analysis of all dependent shots.
