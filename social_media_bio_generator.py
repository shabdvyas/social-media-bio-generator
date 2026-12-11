#!/usr/bin/env python3
"""Social Media Bio Generator - write platform-ready bios in seconds (offline, stdlib only).

Usage:
    python3 social_media_bio_generator.py --name "Shabd Vyas" --role "AI Engineer" --interests "AI,animation,football" --tone professional
"""
import argparse
import random
import sys

LIMITS = {"instagram": 150, "x": 160, "twitter": 160, "linkedin": 220,
          "tiktok": 80, "youtube": 150}

TEMPLATES = {
    "professional": [
        "{role} | {interests_line}\n{tagline}\n{cta}",
        "{name} — {role}\nHelping you with {interests_line}\n{cta}",
        "{role} \u2022 {interests_line}\n{tagline}",
    ],
    "funny": [
        "{role} by day, {interest1} addict by night \U0001f60e\n{tagline}",
        "Professional {interest1} enjoyer \u2728 {role}\n{cta}",
        "I turn {interest1} into {interest2} \U0001f525\n{role} | {cta}",
    ],
    "minimal": [
        "{role}\n{interests_line}",
        "{name} | {role}",
        "{interests_line}\n{cta}",
    ],
    "creator": [
        "{role} \U0001f680\n{interests_line}\nNew {interest1} content every week \u2b07\ufe0f",
        "Teaching {interest1} in simple words \U0001f4da\n{role} | {cta}",
        "{tagline}\n{role} \u2022 {interests_line}",
    ],
}

TAGLINES = [
    "Building in public, one post at a time.",
    "Learning out loud. Join the journey.",
    "DMs open for collabs.",
    "New here? Start with my pinned posts.",
    "Making complex things simple.",
]

CTAS = [
    "Follow for daily tips \u2b07\ufe0f",
    "Link in bio \u2193",
    "DM me 'HI' to say hello!",
    "Follow for more \u2728",
]


def build_bio(name, role, interests, tone="professional", platform="instagram", seed=None):
    rng = random.Random(seed)
    interests = [i.strip() for i in interests if i.strip()]
    if not interests:
        interests = ["learning", "creating"]
    interest1 = interests[0]
    interest2 = interests[1] if len(interests) > 1 else interests[0]
    interests_line = " | ".join(interests)
    limit = LIMITS.get(platform.lower(), 150)
    template = rng.choice(TEMPLATES.get(tone, TEMPLATES["professional"]))
    bio = template.format(
        name=name, role=role, interest1=interest1, interest2=interest2,
        interests_line=interests_line,
        tagline=rng.choice(TAGLINES), cta=rng.choice(CTAS))
    if len(bio) > limit:
        short = template.format(
            name=name, role=role, interest1=interest1, interest2=interest2,
            interests_line=" | ".join(interests[:2]),
            tagline="", cta="").strip()
        bio = short if short and len(short) <= limit else bio[:limit].rsplit(" ", 1)[0]
    return bio, limit


def main(argv=None):
    p = argparse.ArgumentParser(description="Generate a social media bio.")
    p.add_argument("--name", default="Shabd Vyas")
    p.add_argument("--role", default="AI Engineer", help="Your role / what you do")
    p.add_argument("--interests", default="AI,animation,football",
                   help="Comma-separated interests")
    p.add_argument("--tone", choices=list(TEMPLATES), default="professional")
    p.add_argument("--platform", choices=list(LIMITS), default="instagram")
    p.add_argument("--count", type=int, default=3, help="How many bio options to show")
    p.add_argument("--seed", type=int, default=None)
    args = p.parse_args(argv)
    interests = args.interests.split(",")
    print("Bio options for %s (%s, %s, limit %d chars):" % (
        args.name, args.platform, args.tone, LIMITS[args.platform]))
    for i in range(args.count):
        bio, limit = build_bio(args.name, args.role, interests, args.tone,
                               args.platform, seed=(args.seed or 0) + i)
        print("\n--- Option %d (%d/%d chars) ---" % (i + 1, len(bio), limit))
        print(bio)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
