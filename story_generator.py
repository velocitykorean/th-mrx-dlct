"""Channel curriculum + thin wrapper around the shared story engine."""

import json
import os

import config
from metadata_engine import build_metadata
from story_engine import generate_story

MARX_CURRICULUM = [
    {
        "id": "ep_1",
        "topic": "The Riddle of Alienation: How Modern Work Estranges Us from Our Humanity",
        "focus": "A deep philosophical exploration of the 1844 Economic and Philosophic Manuscripts: how wage labor separates human beings from the product of their toil, from nature, from their species-essence (Gattungswesen), and from each other.",
        "thumbnail_title_1": "ALIENATION",
        "thumbnail_title_2": "THE STOLEN SELF",
        "thumbnail_hook": "Why Modern Work Destroys the Soul",
        "acts": [
            ("Act 1: The Labyrinth of Modern Labor", "The paradox of increasing wealth and deepening human exhaustion."),
            ("Act 2: The Four Torments of Estrangement", "Separation from the object, from the act of creation, from species-essence, and from fellow human beings."),
            ("Act 3: Gattungswesen: The Loss of the Creative Spark", "Human beings as creative producers versus mere surviving animals."),
            ("Act 4: The Inversion: When Dead Capital Rules the Living", "How commodities become gods while living labor becomes an expendable commodity."),
            ("Act 5: Beyond the Realm of Necessity", "Reclaiming conscious, creative, and joyful human purpose.")
        ]
    },
    {
        "id": "ep_2",
        "topic": "Commodity Fetishism: The Secret Mysticism of the Marketplace",
        "focus": "Unraveling the brilliant opening chapter of Das Kapital: how social relations between living human beings take on the phantom form of relations between inanimate things.",
        "thumbnail_title_1": "COMMODITY FETISHISM",
        "thumbnail_title_2": "THE PHANTOM VALUE",
        "thumbnail_hook": "How Inanimate Objects Rule Society",
        "acts": [
            ("Act 1: The Mystical Veil of Everyday Objects", "Why a simple wooden table becomes transcendental the moment it enters the market."),
            ("Act 2: Use Value Versus Exchange Value", "The irreconcilable tension between human need and market abstraction."),
            ("Act 3: The Erasure of Human Hands", "How the market conceals the sweat, blood, and time invested in goods."),
            ("Act 4: The Ghost in the Shop Window", "Consumerism as a modern religious enchantment and secular ritual."),
            ("Act 5: Dispelling the Fog of Capital", "Restoring direct, conscious human cooperation over anonymous market forces.")
        ]
    },
    {
        "id": "ep_3",
        "topic": "Historical Materialism: Why Technology and Economics Drive Human Destiny",
        "focus": "The revolutionary philosophy of history: how human societies are shaped not by disembodied ideas or great leaders, but by their material modes of production and class struggle.",
        "thumbnail_title_1": "HISTORICAL MATERIALISM",
        "thumbnail_title_2": "THE MOTOR OF HISTORY",
        "thumbnail_hook": "How Society Actually Evolves",
        "acts": [
            ("Act 1: Turning Hegel on His Head", "Why consciousness does not determine life, but life determines consciousness."),
            ("Act 2: The Handmill and the Steam Mill", "The material forces of production as the foundation of social reality."),
            ("Act 3: Base and Superstructure", "How law, religion, politics, and art reflect economic relations."),
            ("Act 4: The Epochs of Class Struggle", "From ancient slavery and feudal serfdom to modern wage labor."),
            ("Act 5: The Horizon of Emancipation", "The emergence of conditions for true universal human liberation.")
        ]
    },
    {
        "id": "ep_4",
        "topic": "The Secret of Surplus Value: The Hidden Engine of Capital Accumulation",
        "focus": "The core mathematical and economic revelation of Das Kapital: how the purchase of labor-power yields more value than it costs, forming the sole foundation of capitalist profit.",
        "thumbnail_title_1": "SURPLUS VALUE",
        "thumbnail_title_2": "THE HIDDEN EQUATION",
        "thumbnail_hook": "Where Profit Actually Comes From",
        "acts": [
            ("Act 1: The Apparent Equality of the Market", "The illusion of a fair wage and voluntary employment contracts."),
            ("Act 2: Necessary Labor and Surplus Labor", "Dividing the working day into what keeps the worker alive and what enriches the owner."),
            ("Act 3: Absolute Versus Relative Surplus Value", "Lengthening the working hours versus intensifying technology and speed."),
            ("Act 4: Capital as Vampire", "Dead labor that only lives by sucking living labor, and lives the more, the more labor it sucks."),
            ("Act 5: The Inescapable Contradiction", "Why the pursuit of profit constantly undermines its own foundations.")
        ]
    },
    {
        "id": "ep_5",
        "topic": "All That Is Solid Melts into Air: The Creative Destruction of Modernity",
        "focus": "The breathtaking prophetic prose of the Communist Manifesto: capitalism as an unprecedented, titanic hurricane of global transformation that tears down ancient hierarchies.",
        "thumbnail_title_1": "ALL THAT IS SOLID",
        "thumbnail_title_2": "MELTS INTO AIR",
        "thumbnail_hook": "The Permanent Turbulence of Capital",
        "acts": [
            ("Act 1: The Sorcerer Who Unleashed the Whirlwind", "How the bourgeoisie revolutionized production more than all previous generations combined."),
            ("Act 2: The Annihilation of Space by Time", "Global trade networks, instant communication, and the erosion of local borders."),
            ("Act 3: The Dissolution of Ancient Sacraments", "Drowning heavenly ecstasies in the icy water of egotistical calculation."),
            ("Act 4: The Anxious Modern Soul", "Constant revolutionizing of production and everlasting uncertainty."),
            ("Act 5: Taming the Leviathan", "Harnessing the immense productive forces for communal flourishing rather than endless panic.")
        ]
    },
    {
        "id": "ep_6",
        "topic": "The Industrial Reserve Army: Why Capital Cannot Tolerate Full Employment",
        "focus": "The structural necessity of unemployment and precarious gig work in maintaining wage discipline, market competition, and corporate dominance.",
        "thumbnail_title_1": "THE RESERVE ARMY",
        "thumbnail_title_2": "MANUFACTURED SCARCITY",
        "thumbnail_hook": "Why Unemployment Is Built Into the System",
        "acts": [
            ("Act 1: The Fear of the Gate", "How the presence of the unemployed keeps the employed obedient and productive."),
            ("Act 2: The Machine That Replaces the Flesh", "Technological displacement and the creation of surplus populations."),
            ("Act 3: Precarious Existence", "The psychological toll of living on the knife-edge of economic obsolescence."),
            ("Act 4: Artificial Scarcity in an Age of Abundance", "Destroying goods and restricting output while poverty persists."),
            ("Act 5: From Competition to Solidarity", "Recognizing shared human dignity beyond the lottery of the market.")
        ]
    },
    {
        "id": "ep_7",
        "topic": "The Tendency of the Rate of Profit to Fall: The Inherent Crisis of Capital",
        "focus": "Karl Marx's profound economic diagnosis of cyclical crises, technological stagnation, and financial bubbles: why capital's own internal laws drive it toward periodic breakdown.",
        "thumbnail_title_1": "THE RATE OF PROFIT",
        "thumbnail_title_2": "THE INEVITABLE CRASH",
        "thumbnail_hook": "The Built-In Flaw of Capitalism",
        "acts": [
            ("Act 1: The Race to Automate", "Why every firm must adopt expensive machinery to survive competition."),
            ("Act 2: The Organic Composition of Capital", "Replacing living, value-producing workers with constant capital."),
            ("Act 3: The Declining Return", "Why more machinery leads paradoxically to a systemic drop in profit rates."),
            ("Act 4: Financial Speculation as an Escape Hatch", "Debt bubbles, speculative frenzies, and fictitious capital."),
            ("Act 5: The Inevitability of Renewal", "Why capital's solution to crisis is merely sowing the seeds for a greater one.")
        ]
    },
    {
        "id": "ep_8",
        "topic": "The Fetish of Money: The Universal Whore and Alienated God of Mankind",
        "focus": "From Aristotle and Shakespeare to Marx: money as the universal equivalent that converts all human qualities—intelligence, beauty, virtue—into purchasable commodities.",
        "thumbnail_title_1": "THE MONEY GOD",
        "thumbnail_title_2": "THE UNIVERSAL WHORE",
        "thumbnail_hook": "How Currency Distorts Human Values",
        "acts": [
            ("Act 1: From Barter to the Universal Measure", "How a single commodity emerged to represent all human labor."),
            ("Act 2: The Alchemical Inversion", "Money as the supreme power that turns cowardice into courage and stupidity into wisdom."),
            ("Act 3: The Quantified Life", "Evaluating every human relationship by cost-benefit analysis and profit margins."),
            ("Act 4: The Tyranny of the Abstract", "Living for numbers on a ledger rather than tangible sensory experience."),
            ("Act 5: Restoring Human Currency", "Love only exchangeable for love, and trust only exchangeable for trust.")
        ]
    },
    {
        "id": "ep_9",
        "topic": "The Young Hegelians and the Inversion: The Eleventh Thesis on Feuerbach",
        "focus": "The philosophical crucible of Berlin and Paris: breaking with abstract metaphysics to ground philosophy in the material earth and transformative human action.",
        "thumbnail_title_1": "THE ELEVENTH THESIS",
        "thumbnail_title_2": "BEYOND PHILOSOPHY",
        "thumbnail_hook": "From Interpreting the World to Changing It",
        "acts": [
            ("Act 1: The Ghost of Hegel's Absolute Spirit", "The magnificent but detached architecture of German Idealism."),
            ("Act 2: Feuerbach and the Critique of Religion", "Man creating God in his own idealized image."),
            ("Act 3: The Blind Spot of Materialism", "Why vulgar materialism fails to recognize active, revolutionary human praxis."),
            ("Act 4: The Lightning Bolt of the Eleventh Thesis", "The profound declaration that thought without action is sterile contemplation."),
            ("Act 5: Philosophy Realized in Life", "The union of rigorous theoretical intellect with practical human liberation.")
        ]
    },
    {
        "id": "ep_10",
        "topic": "The Realm of Freedom: Marx's True Vision of Human Flourishing",
        "focus": "Debunking the caricature of totalitarian bureaucracy: Marx's ultimate philosophical vision of a society where the free development of each is the condition for the free development of all.",
        "thumbnail_title_1": "THE REALM OF FREEDOM",
        "thumbnail_title_2": "BEYOND NECESSITY",
        "thumbnail_hook": "The True Vision of Human Flourishing",
        "acts": [
            ("Act 1: The Realm of Necessity", "The unavoidable work required to maintain biological existence."),
            ("Act 2: Where the Realm of Freedom Begins", "True freedom flourishing only beyond the threshold of compulsory labor."),
            ("Act 3: Free Time as the True Measure of Wealth", "Replacing accumulated capital with accumulated opportunities for creative growth."),
            ("Act 4: The Versatile Human Being", "To hunt in the morning, fish in the afternoon, rear cattle in the evening, and criticize after dinner."),
            ("Act 5: The Free Association of Free Beings", "A society worthy of the magnificent creative capacities of human consciousness.")
        ]
    }
]


def _history_records():
    records = []
    seen_files = set()
    for filename in ("published_videos.json", "history.json"):
        path = os.path.join(config.BASE_DIR, filename)
        if not os.path.exists(path):
            continue
        try:
            with open(path, "r", encoding="utf-8") as handle:
                data = json.load(handle)
        except Exception:
            continue
        if not isinstance(data, list):
            continue
        for item in data:
            if not isinstance(item, dict):
                continue
            key = item.get("video_file") or (item.get("date", "") + str(item.get("episode", "")))
            if key in seen_files:
                continue
            seen_files.add(key)
            records.append(item)
    return records


def load_history_topics():
    topics = []
    seen = set()
    for record in _history_records():
        topic = (record.get("topic") or "").strip()
        key = topic.lower()
        if topic and key not in seen:
            seen.add(key)
            topics.append(topic)
    return topics


def load_history_hashes():
    return {record["dialogue_hash"] for record in _history_records() if record.get("dialogue_hash")}


def generate_full_podcast_story(target_minutes=20.0, topic=None, ep_num=1):
    print(f"[StoryGenerator] Preparing an original episode #{ep_num} (Target: {target_minutes:.1f} mins)...")
    return generate_story(
        ep_num=ep_num,
        curriculum=MARX_CURRICULUM,
        past_topics=load_history_topics(),
        past_hashes=load_history_hashes(),
        topic=topic,
        target_minutes=target_minutes,
    )


def generate_metadata(topic, total_duration_sec, chapters, ep_num=1, story=None):
    payload = dict(story or {})
    payload["topic"] = payload.get("topic") or topic
    payload["chapters"] = chapters
    return build_metadata(payload, total_duration_sec, ep_num)
