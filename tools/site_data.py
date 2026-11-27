"""All site content lives here. Edit this file, then run: python tools/build.py"""

PROFILE = {
    "name": "Muhammad Saqib",
    "title": "Unity Game Developer",
    "subtitle": "Senior Software Engineer at Devsinc · Tensei Games",
    "intro": (
        "I build mobile, multiplayer and casual games end to end, from core loops and level design "
        "to the systems that keep them running with real players: multiplayer, live backends, ads, "
        "analytics and releases. 4+ years in Unity and C#, now also building MetaHuman characters in Unreal Engine 5."
    ),
    "email": "muhammadsaqibdev37@gmail.com",
    "whatsapp": "923249056074",
    "phone_display": "+92 324 9056074",
    "linkedin": "https://www.linkedin.com/in/muhammad-saqib5436",
    "github": "https://github.com/MuhammadSaqibShoaib",
    "resume": "Muhammad%20Saqib%20Unity%20Resume.pdf",
    "location": "Lahore, Pakistan · open to remote",
    "site_url": "https://muhammadsaqibshoaib.github.io/",
}

STATS = [
    ("4+", "years in Unity and C#"),
    ("10+", "shipped projects"),
    ("5", "platforms: Android, iOS, PC, WebGL, Quest"),
    ("UE5", "Unreal Engine 5 and MetaHuman"),
]

FILTERS = [
    ("all", "All work"),
    ("mobile", "Mobile and casual"),
    ("multiplayer", "Multiplayer"),
    ("xr", "XR, Web and Unreal"),
]

PROJECTS = [
    {
        "slug": "golden-mend",
        "title": "Golden Mend",
        "tagline": "Kintsugi puzzle game, built solo in 9 days",
        "tags": ["mobile"],
        "platforms": "Android",
        "role": "Game designer and Unity developer (solo)",
        "solo": True,
        "overview": (
            "A calm mobile puzzle game about kintsugi: rebuild broken pottery shard by shard and watch gold "
            "seams form. I designed and built it end to end in Unity 6 in 9 days, with production systems "
            "for ads, analytics, consent and automated testing."
        ),
        "built": [
            "30 hand-shaped levels, each proven winnable by a custom solver I wrote.",
            "90 automated tests and layered C# assemblies (about 9.7k lines).",
            "LevelPlay ads (ironSource and Unity Ads) with fair pacing for rewarded and interstitial ads.",
            "GDPR and CCPA consent flow, and GameAnalytics per-level funnels.",
            "Responsive glass UI that scales from tall phones to tablets.",
        ],
        "highlights": [("9 days", "concept to finished game"), ("30", "levels, all solver-proven"),
                       ("90", "automated tests"), ("9.7k", "lines of C#")],
        "stack": ["Unity 6", "C#", "LevelPlay", "GameAnalytics", "Unity Test Framework"],
        "video": {"type": "drive", "id": "11koHVGg7074twLnZ8A5aO1d5PV8wvmR6"},
        "links": [],
        "pdf": ("golden-mend-case-study.pdf", "Read the full case study (PDF)"),
        "images": ["cover", "gameplay", "monetization", "meta", "problems-solved", "analytics-difficulty", "architecture"],
    },
    {
        "slug": "rocket-roadster",
        "title": "Rocket Roadster",
        "tagline": "Neon endless racer, designed and built solo",
        "tags": ["mobile"],
        "platforms": "Android",
        "role": "Game designer, UI designer and Unity developer (solo)",
        "solo": True,
        "overview": (
            "An endless neon arcade racer for mobile. Dodge traffic, chain near-misses into score combos, jump "
            "canyons and spend earnings in the garage. I designed the game and the full UI, built it in Unity "
            "and released it on Google Play."
        ),
        "built": [
            "Lane hopping, near-miss combos, canyon jumps, daily runs, quests and ranks.",
            "Explored five complete UI directions in Figma, then built the final Neon Arcade theme.",
            "Garage with cars, paint and trails, plus run-end results and rewards.",
            "Crashlytics, settings and privacy screens, and the Google Play release.",
        ],
        "highlights": [("Solo", "design, UI and code"), ("5", "UI directions explored"), ("Play", "released on Google Play")],
        "stack": ["Unity", "C#", "Figma", "Crashlytics", "Google Play"],
        "video": {"type": "drive", "id": "1ItePR1f0InPlNfS2HrcoOizxlrB42X--"},
        "links": [],
        "images": ["cover", "gameplay", "run-end", "garage", "daily-quests-ranks", "settings-privacy"],
    },
    {
        "slug": "shiboshi-rush",
        "title": "Shiboshi Rush",
        "tagline": "Hybrid-casual army-cannon battler",
        "tags": ["mobile"],
        "platforms": "Android",
        "role": "Unity developer",
        "overview": (
            "Aim a cannon, fire a Shiboshi army through multiplier gates and around obstacles, and overwhelm "
            "enemy castles and bosses across 15 levels in several biomes."
        ),
        "built": [
            "Crowd gameplay with object pooling for hundreds of on-screen units.",
            "15 hand-built levels across desert, water and other biomes.",
            "Cannon and Shiboshi shops with saved progress.",
            "GameAnalytics, Firebase and ironSource ads.",
        ],
        "highlights": [("15", "levels across biomes"), ("100s", "of pooled units on screen")],
        "stack": ["Unity", "C#", "Object pooling", "ironSource", "GameAnalytics", "Firebase"],
        "video": {"type": "youtube", "id": "fpdYu3BtHc0"},
        "links": [],
        "images": ["cover", "gameplay", "biomes", "level-design", "trailer"],
    },
    {
        "slug": "sacred-tails",
        "title": "Sacred Tails",
        "tagline": "Cross-platform multiplayer monster battler",
        "tags": ["multiplayer", "mobile"],
        "platforms": "PC · Android · iOS",
        "role": "Unity software engineer",
        "overview": (
            "A turn-based creature battler live on PC, iOS and Android, with PvP tournaments, PvE quests and a "
            "shared social town. I built core multiplayer and backend systems and led the iOS port."
        ),
        "built": [
            "Custom multiplayer architecture and real-time on-chain data sync with the Web3 SDK.",
            "Modular quest system with dynamic objectives and progress tracking.",
            "PlayFab leaderboards, NFT asset loading from IPFS via GraphQL, and the desktop launcher.",
            "Ported PC to iOS, cutting build size from 3GB to 1GB and RAM from 6–8GB to under 3GB.",
        ],
        "highlights": [("3", "platforms, one shared progress"), ("3GB→1GB", "iOS build size"), ("<3GB", "RAM, down from 6–8GB")],
        "stack": ["Unity", "C#", "Custom multiplayer", "PlayFab", "Addressables", "Web3"],
        "video": {"type": "youtube", "id": "ie_Wk76ySac"},
        "links": [("Google Play", "https://play.google.com/store/apps/details?id=com.Timba.SacredTail&hl=en"),
                  ("Official site", "https://www.sacredtails.com/")],
        "images": ["cover", "pvp-battles", "tournaments", "quests", "social-town", "world"],
    },
    {
        "slug": "shiba-eternity",
        "title": "Shiba Eternity",
        "tagline": "Collectible card battler on mobile and web",
        "tags": ["multiplayer", "mobile"],
        "platforms": "Android · iOS · WebGL",
        "role": "Unity game developer",
        "overview": (
            "A mid-core strategy card battler on Android, iOS and WebGL. I built multiplayer, backend features "
            "and the store, and implemented the UI from the production Figma design system."
        ),
        "built": [
            "Photon PUN2 multiplayer with paid-entry ranked matchmaking, tournaments and referrals.",
            "PlayFab and Azure Functions for leaderboards, matchmaking and player data.",
            "Xsolla store, MetaMask sign-in and $SHIB rewards.",
            "WebGL delivery via S3 and CloudFront; Factory and Observer patterns across three platforms.",
        ],
        "highlights": [("3", "platforms from one codebase"), ("PvP", "ranked and tournament modes")],
        "stack": ["Unity", "Photon PUN2", "PlayFab", "Azure", "Xsolla"],
        "video": {"type": "youtube", "id": "Ld8YlcVl9fk", "start": 71},
        "links": [],
        "images": ["cover", "pvp-battles", "game-modes", "leaderboards", "collection", "web3-wallet", "social"],
    },
    {
        "slug": "mythya",
        "title": "Mythya: Realm of War",
        "tagline": "Mythological base-building strategy",
        "tags": ["mobile"],
        "platforms": "Android",
        "role": "Unity developer",
        "overview": (
            "A base-building strategy game for Android. Players pick one of three realms, build a 3D city, "
            "summon heroes, train troops and progress through a tech tree and quests."
        ),
        "built": [
            "Three realms (Hellas, Tianlong, Khemeth) with commanders, special units and faction bonuses.",
            "City building, worker queues, hero summoning and levelling, barracks and tech tree.",
            "Firebase Firestore cloud saves and Immutable Passport sign-in.",
        ],
        "highlights": [("3", "playable realms")],
        "stack": ["Unity", "C#", "Firebase", "Immutable Passport"],
        "video": {"type": "drive", "id": "1yAc4jjTy9drmBxGwxaKllrBmIUETjDLB"},
        "links": [],
        "images": ["cover", "realm-selection", "faction", "city", "systems"],
    },
    {
        "slug": "shaper",
        "title": "Shaper",
        "tagline": "Online 4-player hex strategy board game",
        "tags": ["multiplayer"],
        "platforms": "WebGL",
        "role": "Multiplayer Unity engineer (lead contributor)",
        "overview": (
            "An online hex-island strategy game for up to 4 players in the browser. I built most of the "
            "networked rules with Photon PUN2."
        ),
        "built": [
            "Synced dice, resources and turns, with validated building placement.",
            "Robber and all development cards, plus alliances and skill tokens.",
            "Public lobbies with room codes, disconnect handling, chat and turn history.",
        ],
        "highlights": [("4", "players per match"), ("WebGL", "runs in the browser")],
        "stack": ["Unity", "C#", "Photon PUN2", "WebGL"],
        "video": None,
        "links": [],
        "images": ["cover", "systems", "build-mode"],
    },
    {
        "slug": "virtual-patient",
        "title": "Virtual Patient Avatars",
        "tagline": "MetaHuman patients in Unreal Engine 5",
        "tags": ["xr"],
        "platforms": "Unreal Engine 5.8 · PC",
        "role": "Unreal and MetaHuman developer",
        "overview": (
            "Photorealistic MetaHuman virtual patients that medical students talk to and assess, for a "
            "healthcare-training platform. I own the shared avatar framework."
        ),
        "built": [
            "One parent Blueprint every patient inherits: a new patient is just a mesh plus calibration data.",
            "Spawn-on-demand controller and emotions with 1–5 intensity.",
            "Procedural idle: blinks, gaze, breathing and head motion, plus additive facial affect.",
            "Multi-avatar Live Link lip-sync and Pixel Streaming optimisation.",
        ],
        "highlights": [("1", "parent Blueprint for all patients"), ("1–5", "emotion intensity levels")],
        "stack": ["Unreal Engine 5.8", "MetaHuman", "Blueprint", "Live Link", "Pixel Streaming"],
        "video": {"type": "drive", "id": "14OL--LynYXkptdB5tK9Sag2wPlF_TAzX"},
        "links": [],
        "images": ["cover", "patient-library", "control-panel", "facial-affect", "idle-engage", "systems"],
    },
    {
        "slug": "gosiverse",
        "title": "Gosiverse",
        "tagline": "Branded multiplayer 3D world",
        "tags": ["multiplayer", "xr"],
        "platforms": "WebGL · Android",
        "role": "Unity developer",
        "overview": (
            "A branded 3D social world for a national insurance provider. Players pick an avatar, explore a "
            "desert hub and headquarters plaza, and learn through interactive info boards."
        ),
        "built": [
            "Real-time multiplayer with Photon Fusion and live voice chat with Photon Voice.",
            "Interactive info boards, characters and points of interest.",
            "Bilingual Arabic and English UI with right-to-left text support.",
        ],
        "highlights": [("2", "languages, including Arabic RTL")],
        "stack": ["Unity", "Photon Fusion", "Photon Voice", "WebGL"],
        "video": None,
        "links": [("Play on itch.io", "https://mrhsm.itch.io/gosiverse")],
        "images": ["cover", "interactive-world", "environment", "hq-zone"],
    },
    {
        "slug": "wondr",
        "title": "Wondr",
        "tagline": "Location-based social AR app",
        "tags": ["mobile"],
        "platforms": "Android · iOS",
        "role": "Senior software engineer (one of two main contributors)",
        "overview": (
            "A map-based social app where users drop photo and video bits and time capsules at real-world "
            "places. Unity runs embedded inside the native Android app."
        ),
        "built": [
            "Map flows, geohashed events, bits and time capsules.",
            "Google and Apple sign-in, FCM push notifications, profiles and media uploads.",
            "Badges, leaderboards, likes and account deletion.",
            "Native Android-to-Unity bridge, shader pre-warming and map performance fixes.",
        ],
        "highlights": [("200+", "commits as a main contributor"), ("2", "platforms")],
        "stack": ["Unity", "Firebase", "Android JNI", "AR Foundation"],
        "video": None,
        "links": [],
        "images": ["cover", "systems"],
    },
    {
        "slug": "workspace",
        "title": "Workspace",
        "tagline": "Collaborative 3D office in the browser",
        "tags": ["multiplayer", "xr"],
        "platforms": "WebGL",
        "role": "Associate software engineer",
        "overview": (
            "A real-time collaborative 3D workspace that runs in the browser, with presence, spatial voice "
            "and Slack messaging."
        ),
        "built": [
            "Player movement and presence with Photon Fusion.",
            "Agora spatial voice chat in meeting rooms.",
            "Custom Node.js server and Slack Events API for in-app messaging.",
            "WebGL build tuned for fast loading and smooth frame rates.",
        ],
        "highlights": [],
        "stack": ["Unity", "Photon Fusion", "Agora", "Node.js", "Slack API"],
        "video": None,
        "links": [],
        "images": ["cover"],
    },
    {
        "slug": "metaplex",
        "title": "Metaplex",
        "tagline": "Multiplayer AR and VR experiences",
        "tags": ["multiplayer", "xr"],
        "platforms": "Meta Quest · Mobile AR",
        "role": "Associate software engineer",
        "overview": (
            "Cross-platform AR and VR experiences for Meta Quest and mobile, with spatial interaction and "
            "networked multiplayer."
        ),
        "built": [
            "Spatial interactions and immersive UI.",
            "Networked multiplayer with Photon Fusion.",
            "Player progression and cloud saves with PlayFab, tuned for standalone VR.",
        ],
        "highlights": [],
        "stack": ["Unity", "XR Toolkit", "Meta Quest", "Photon Fusion", "PlayFab"],
        "video": None,
        "links": [],
        "images": ["cover"],
    },
]

EXPERIENCE = [
    ("2025 – Present", "Senior Software Engineer", "Tensei Games · Devsinc",
     "Casual and multiplayer games, live backends, mentoring 4 new hires and Jenkins CI/CD."),
    ("2024 – 2025", "Software Engineer", "Tensei Games · Devsinc", ""),
    ("2023 – 2024", "Associate Software Engineer", "Tensei Games · Devsinc", ""),
    ("Feb – Sep 2022", "Game Developer", "HexaExperts",
     "2D and hyper-casual client games, Photon and PlayFab features."),
    ("Jul – Aug 2022", "Game Programmer Intern", "Mindstorm Studios",
     "Led a team of 4 in the Mindstorm Rookie Game Jam."),
    ("2020 – 2022", "Game Developer", "Freelance",
     "Unity games and prototypes."),
]

EDUCATION = ("2019 – 2023", "BS Information Technology", "PUCIT, University of the Punjab")

SKILLS = [
    ("Gameplay", "Core loops, level design, puzzle solvers, state machines, physics, object pooling, UI/UX"),
    ("Multiplayer", "Photon Fusion, PUN2, Netcode, custom architectures, lobbies, matchmaking"),
    ("Backend", "PlayFab, Firebase, Azure Functions, Node.js"),
    ("Monetization", "LevelPlay, ironSource, Unity Ads, IAP, Xsolla, GameAnalytics, GDPR/CCPA"),
    ("Performance", "Profiler, Addressables, texture and memory budgets, WebGL optimisation"),
    ("XR and Unreal", "XR Toolkit, OpenXR, Meta Quest, Unreal Engine 5, MetaHuman, Live Link"),
    ("Quality and release", "Unity Test Framework, Jenkins CI/CD, Git, Plastic SCM, Google Play, App Store"),
]

LOGOS = ["unity", "photon", "playfab", "firebase", "azure", "aws", "node", "agora", "meta",
         "google-play", "app-store", "xcode"]
