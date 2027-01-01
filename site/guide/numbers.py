"""Balance numbers for the player guide, read out of the game once and kept here.

Every value below was verified against the game and describes the 1.16.4
release. Language files
never hard-code a number: they use {token} placeholders that build.py fills from
this file, so a balance change is a one-line edit here instead of a 30-file sweep.

Values are stored as real numbers, never as pre-formatted strings, because the
thousands separator and the decimal mark differ per language (1.000 / 0,5 in
Turkish, 1,000 / 0.5 in English). build.py formats them with the locale each
language file declares.
"""

DATE = "2027-01-02"

CURRENCY_COUNT = 11

# Unlock floor = floor(15 * (order - 1) ^ 1.8), buy cost = 50 * 8 ^ (order - 2).
PICKAXE_COUNT = 45
PICKAXE_FIRST_COST = 5
PICKAXE_SECOND_COST = 50
PICKAXE_COST_GROWTH = 8
PICKAXE_UPGRADE_GROWTH_PERCENT = 6
PICKAXE_SECOND_FLOOR = 15
PICKAXE_TENTH_FLOOR = 782
PICKAXE_LAST_FLOOR = 13624
PICKAXE_SKILL_COUNT = 6

# Pickaxe, suit and pet skill assets: previewLevel / requiredLevel (330 assets)
ITEM_SKILL_LEVELS = [5, 25, 125, 625, 3125, 15625]

# exponentBonusStartLevel / exponentBonusLevelStepPerThreshold / exponentBonusPerThreshold,
# identical in the pickaxe, suit and pet general assets.
BONUS_START_LEVEL = 100
BONUS_LEVEL_STEP = 150
BONUS_POWER_STEP = 0.05

SUIT_COUNT = 5
SUIT_BASE_HEAT_RESISTANCE = 50
SUIT_HEAT_PER_LEVEL_PERCENT = 5
SUIT_UPGRADE_GROWTH_PERCENT = 8.4
SUIT_PANEL_FLOOR = 130
SUIT_SKILL_COUNT = 6

TEMPERATURE_GROWTH = 1.04
TEMPERATURE_SAFE_RATIO = 1.5
TEMPERATURE_WORST_RATIO = 0.5
TEMPERATURE_WORST_DAMAGE_PERCENT = 95

PET_COUNT = 5
PET_COSTS = [150, 175, 200, 225, 250]
PET_DPS_PERCENT_PER_LEVEL = 5
PET_UPGRADE_GROWTH_PERCENT = 7
PET_PANEL_FLOOR = 620
PET_SKILL_COUNT = 6

WORKER_COUNT = 5
WORKER_SLOT_FLOORS = [650, 900, 1100, 1350, 1650]
WORKER_TICK_SECONDS = 1
WORKER_INCOME_GROWTH_PERCENT = 1
WORKER_ELEMENTIUM_GROWTH_PERCENT = 0.5
WORKER_UPGRADE_COST = 1
WORKER_UPGRADE_GROWTH_PERCENT = 6

CRIT_CHANCE_PERCENT = 5
CRIT_MULTIPLIER = 1.5
CRIT_CHANCE_CAP = 100

SKILL_COUNT = 8
SKILL_LEVELS = 7
SKILL_TOTAL_COST = 63
SKILL_ALL_TOTAL_COST = 504
SKILL_LINE_FLOOR = 50
SKILL_TREE_FLOOR = 360
SKILLS = [
    ("skill_ore_breaker", 50, (30, 540), (90, 180), ("hits", 7, 13)),
    ("skill_anger_click", 100, (40, 660), (210, 300), ("multiplier", 2, 5)),
    ("skill_critical_strike", 150, (30, 600), (150, 240), ("multiplier", 1.3, 1.9)),
    ("skill_rampage", 200, (40, 840), (160, 480), ("multiplier", 2, 3.5)),
    ("skill_golden_frenzy", 250, (50, 1020), (290, 660), ("multiplier", 2, 5)),
    ("skill_heat_resistance", 300, (30, 660), (140, 300), ("multiplier", 2, 5)),
    ("skill_overcharge", 350, (20, 1200), (20, 840), ("multiplier", 1.5, 3)),
    ("skill_time_reversal", 400, (0, 1200), (0, 840), ("cut", 300, 1020)),
]

ORE_TYPE_COUNT = 40
ORE_STONE_MIN = 1
ORE_STONE_MAX = 5
DURATION_FLOOR_INTERVAL = 10
DURATION_FLOOR_SECONDS = 20
DURATION_FLOOR_HEALTH_MULTIPLIER = 3
DURATION_FLOOR_GOLD_MULTIPLIER = 2
ARMORED_FLOOR_INTERVAL = 100
ARMORED_FLOOR_SECONDS = 25
ARMORED_FLOOR_HEALTH_MULTIPLIER = 5
ARMORED_FLOOR_GOLD_MULTIPLIER = 3
ARMORED_FLOOR_SHIELD_PERCENT = 15
ELITE_FLOOR_INTERVAL = 1000
ELITE_FLOOR_SECONDS = 30
ELITE_FLOOR_HEALTH_MULTIPLIER = 6
ELITE_FLOOR_GOLD_MULTIPLIER = 4
ELITE_FLOOR_SHIELD_PERCENT = 25
DIFFICULTY_CYCLE_FLOORS = 100
# Floor each of the 40 elements joins the mine at; the first five are there from the start.
ELEMENT_FLOORS = [
    0, 0, 0, 0, 0, 50, 140, 250, 390, 540, 710, 890, 1090, 1300, 1530, 1760, 2010, 2260, 2530, 2810,
    3090, 3390, 3690, 4000, 4320, 4650, 4980, 5330, 5680, 6040, 6400, 6780, 7160, 7540, 7940, 8340,
    8740, 9160, 9570, 10000,
]

RARE_ORE_COUNT = 5
RARE_ORE_BEST_ODDS = 10000
RARE_ORE_WORST_ODDS = 1000000
RARE_ORE_NAME_KEYS = ["rare_ore_1", "rare_ore_2", "rare_ore_3", "rare_ore_4", "rare_ore_5"]

# Essence = floor(200 * 20 ^ (0.004 * (highest floor - 100))).
PRESTIGE_FIRST_FLOOR = 100
PRESTIGE_PANEL_FLOOR = 100
PRESTIGE_ESSENCE_AT_200 = 662
PRESTIGE_ESSENCE_AT_300 = 2197
PRESTIGE_ESSENCE_AT_500 = 24136
PRESTIGE_ESSENCE_AT_1000 = 9654682
PRESTIGE_PARAMETER_COUNT = 7
PRESTIGE_PARAMETER_FIRST_COST = 2
PRESTIGE_PARAMETER_COST_GROWTH_PERCENT = 2.5
PRESTIGE_PARAMETERS = [
    ("prestige_dps", "effect_dps", 4),
    ("prestige_click", "effect_click", 4),
    ("prestige_gold", "effect_gold", 1),
    ("prestige_crit_chance", "effect_crit_chance", 0.1),
    ("prestige_crit_multiplier", "effect_crit_multiplier", 0.1),
    ("prestige_heat", "effect_heat", 1),
    ("prestige_click_from_dps", "effect_click_from_dps", 0.1),
]

# (boss, health mantissa, health exponent, seconds, essence, ore stone)
BOSS_COUNT = 10
BOSS_FLOOR = 240
BOSS_KEY_COST = 1
BOSSES = [
    ("boss_1", 1.488, 9, 30, 716, 2500),
    ("boss_2", 2.4717, 11, 25, 2374, 5000),
    ("boss_3", 5.7587, 13, 20, 10000, 10000),
    ("boss_4", 8.9449, 16, 20, 53525, 20000),
    ("boss_5", 1.9643, 20, 20, 364115, 40000),
    ("boss_6", 2.8759, 24, 20, 3147600, 80000),
    ("boss_7", 5.8941, 28, 15, 34578000, 160000),
    ("boss_8", 1.6929, 33, 15, 482735000, 320000),
    ("boss_9", 3.2523, 38, 15, 8564500000, 640000),
    ("boss_10", 8.876, 43, 10, 193095000000, 1280000),
]
NIGHTMARE_HEALTH_MULTIPLIER = 10
NIGHTMARE_REWARD_MULTIPLIER = 1.5

TITLE_COUNT = 100
TITLE_FIRST_FLOOR = 1
TITLE_LAST_FLOOR = 50000
TITLE_EFFECT_STEP = 0.12
TITLE_EFFECT_UNLOCKS = [2, 6, 11, 16, 21, 26, 31]

TASK_PANEL_FLOOR = 300
TASK_SLOT_FLOORS = [300, 400, 500, 600, 700, 800]
TASK_SLOT_COUNT = 6
TASK_ACCEPT_COST = 200
TASK_REFRESH_COST = 25
TASK_DURATION_MINUTES = 60
TASK_TYPE_COUNT = 10
TASK_RARITY_COUNT = 6
TASK_REWARD_MIN = 50
TASK_REWARD_MAX = 500
TASKIUM_PER_CLICK = 1

DAILY_MISSION_FLOOR = 270
DAILY_MISSION_COUNT = 5
DAILY_MISSION_BOOST_MINUTES = 10
DAILY_MISSION_BOOST_MULTIPLIER = 2

TRADE_FLOOR = 330
TRADE_SKILL_STONE_TO_ORE_STONE = 5000
TRADE_ORE_STONE_TO_ESSENCE = 200
TRADE_ORE_STONE_TO_SKILL_STONE = 5000
TRADE_ORE_STONE_TO_ELEMENTIUM = 10
TRADE_ELEMENTIUM_TO_ECTOPLASM = 10
TRADE_TIER_RATIO = 10

# (rarity, min affixes, max affixes, drop floor, dust %, piece %, craft dust, craft fee in ore stone,
#  dismantle dust refund, power multiplier)
ENCHANT_TIERS = [
    ("rarity_uncommon", 1, 1, 500, 5, 0.5, 10, 40, 5, 1),
    ("rarity_rare", 1, 2, 1000, 2, 0.1, 20, 200, 10, 2),
    ("rarity_epic", 2, 3, 2000, 1, 0.03, 30, 1000, 15, 4),
    ("rarity_legendary", 3, 4, 4000, 0.5, 0.01, 50, 5000, 25, 6),
]
ENCHANT_TIER_COUNT = 4
ENCHANT_SLOT_COUNT = 8
ENCHANT_SLOT_FLOORS = [500, 800, 1300, 2000, 3000, 4500, 7000, 10000]
ENCHANT_FALLOFF_FLOORS = 100
ENCHANT_FALLOFF_MIN_PERCENT = 10
INVENTORY_FLOOR = 450

BALLOON_FLOOR = 50
BALLOON_MIN_SECONDS = 500
BALLOON_MAX_SECONDS = 700
BALLOON_MULTIPLIER = 6
CRYSTAL_FLOOR = 200
CRYSTAL_MIN_SECONDS = 800
CRYSTAL_MAX_SECONDS = 1300
CRYSTAL_BONUS_SECONDS = 10
CRYSTAL_BONUS_HEALTH_MULTIPLIER = 10
CRYSTAL_BONUS_GOLD_MULTIPLIER = 14

OFFLINE_MIN_MINUTES = 60
OFFLINE_MAX_HOURS = 12
PLAYTIME_REWARD_MINUTES = 60
PLAYTIME_REWARD_MULTIPLIER = 50

LUCKY_FLOOR = 160
LUCKY_SLOT_COUNT = 8
LUCKY_CYCLE_HOURS = 3
LUCKY_FREE_SPINS = 1
LUCKY_FIRST_PAID_SPIN = 10
LUCKY_DIAMOND_REWARD = 50

ACHIEVEMENT_TYPE_COUNT = 46
ACHIEVEMENT_COUNT = 73

DAILY_KEY_AMOUNT = 1

DIAMOND_PACKS = [200, 550, 1150, 2400, 6250, 14000]
KEY_PACKS = [3, 7, 15]
# Diamond, Essence, Skill Stone, Dungeon Key, Abyss Key
PACKAGE_STARTER_CONTENTS = [750, 100, 5, 2, 2]
PACKAGE_SMALL_CONTENTS = [500, 100, 10, 1, 1]
PACKAGE_BIG_CONTENTS = [1000, 200, 20, 3, 3]
PACKAGE_LARGE_CONTENTS = [1500, 300, 30, 5, 5]
PREMIUM7_DAYS = 7
PREMIUM7_CLICK_MULTIPLIER = 5
PREMIUM7_DPS_MULTIPLIER = 5
PREMIUM7_GOLD_MULTIPLIER = 3
PREMIUM7_HEAT_MULTIPLIER = 3
PREMIUM7_OFFLINE_MULTIPLIER = 2

PREMIUM30_DAYS = 30
PREMIUM30_CLICK_MULTIPLIER = 7
PREMIUM30_DPS_MULTIPLIER = 7
PREMIUM30_GOLD_MULTIPLIER = 4.5
PREMIUM30_HEAT_MULTIPLIER = 3.5
PREMIUM30_OFFLINE_MULTIPLIER = 2.5
INFINITY_ITEMS = [
    ("infinity_power", 350, ("multiplier", 4)),
    ("infinity_income", 350, ("multiplier", 3)),
    ("infinity_armor", 350, ("multiplier", 2)),
    ("infinity_speed", 550, ("multiplier", 1.5)),
    ("infinity_clicker", 600, ("clicks", 7)),
]
TIME_SKIP_HOURS = [8, 16, 24]
TIME_SKIP_PRICES = [130, 247, 481]
CHEST_PRICE = 75
CHEST_MIXED_PRICE = 100
GOLEM_EGG_PRICE = 500
# (rarity, "dust" or "piece", amount, weight out of 1000)
CHEST_REWARDS = [
    ("rarity_uncommon", "dust", 250, 170),
    ("rarity_uncommon", "piece", 26, 160),
    ("rarity_rare", "dust", 180, 150),
    ("rarity_rare", "piece", 9, 150),
    ("rarity_epic", "dust", 150, 100),
    ("rarity_epic", "piece", 5, 100),
    ("rarity_legendary", "dust", 130, 90),
    ("rarity_legendary", "piece", 3, 80),
]

ELEVATOR_FLOOR = 200

WEATHER_FLOORS = [
    ("weather_dust_storm", 120),
    ("weather_heat_wave", 250),
    ("weather_thunderstorm", 400),
    ("weather_blizzard", 550),
]

CHARACTER_FLOOR = 390
SHOP_FLOOR = 450
SMITH_FLOOR = 530

ARENA_FLOOR = 560
ARENA_LEAGUE_COUNT = 5

GOLEM_FLOOR = 680
ABYSS_FLOOR = 740

RUNE_COUNT = 5
RUNE_FLOORS = [420, 500, 590, 690, 790]
RUNE_SCROLL_FLOOR = 710
RUNE_SCROLL_SLOT_COUNT = 4
RUNE_SCROLL_SLOT_FLOORS = [710, 1000, 2000, 4000]
RUNE_SCROLL_TIER_COUNT = 4

SOUL_COUNT = 5
SOUL_FLOORS = [1500, 2500, 4000, 6000, 10000]

LIBRARY_FLOOR = 590
LIBRARY_BOOK_COUNT = 24
LIBRARY_CHEST_COUNT = 3
LIBRARY_MAX_STARS = 5

CONTRACT_COUNT = 9
CONTRACT_MAX_SELECTED = 2
CONTRACT_REWARD_PERCENTS = [50, 100, 150, 300]

ASCENSION_FLOOR = 1000

# (name from names.py, floor that has to be passed); the systems of the guide in the order they open.
UNLOCKS = [
    ("panel_awakening", PRESTIGE_FIRST_FLOOR),
    ("panel_lucky_spin", LUCKY_FLOOR),
    ("panel_elevator", ELEVATOR_FLOOR),
    ("ore_gold_crystal", CRYSTAL_FLOOR),
    ("panel_dungeon", BOSS_FLOOR),
    ("panel_daily_missions", DAILY_MISSION_FLOOR),
    ("panel_tasks", TASK_PANEL_FLOOR),
    ("panel_trader", TRADE_FLOOR),
    ("panel_skill_tree", SKILL_TREE_FLOOR),
    ("panel_character", CHARACTER_FLOOR),
    ("panel_runes", RUNE_FLOORS[0]),
    ("panel_shop", SHOP_FLOOR),
    ("panel_inventory", INVENTORY_FLOOR),
    ("panel_enchantments", ENCHANT_SLOT_FLOORS[0]),
    ("panel_smith", SMITH_FLOOR),
    ("panel_arena", ARENA_FLOOR),
    ("panel_library", LIBRARY_FLOOR),
    ("panel_pets", PET_PANEL_FLOOR),
    ("panel_workers", WORKER_SLOT_FLOORS[0]),
    ("panel_golems", GOLEM_FLOOR),
    ("rune_scrolls", RUNE_SCROLL_FLOOR),
    ("panel_abyss", ABYSS_FLOOR),
    ("panel_ascension", ASCENSION_FLOOR),
    ("panel_souls", SOUL_FLOORS[0]),
]

SAVE_SECONDS = 15

LANGUAGE_COUNT = 30

SCALARS = [key for key, value in list(globals().items()) if key.isupper() and isinstance(value, (int, float))]
