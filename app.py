import os
import random
from datetime import datetime, date, timedelta

import streamlit as st

st.set_page_config(
    page_title="TravelAI — Travel Agent",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

DESTINATION_TEMPLATES = {
    "delhi": {
        "region": "Asia",
        "weather": "hot summers and cool winters",
        "highlights": ["Red Fort", "Qutub Minar", "India Gate", "Chandni Chowk", "Lotus Temple"],
    },
    "mumbai": {
        "region": "Asia",
        "weather": "tropical coastal climate",
        "highlights": ["Gateway of India", "Marine Drive", "Colaba Causeway", "Elephanta Caves", "Chowpatty Beach"],
    },
    "goa": {
        "region": "Asia",
        "weather": "sunny beaches and warm breeze",
        "highlights": ["Baga Beach", "Anjuna Flea Market", "Basilica of Bom Jesus", "Dudhsagar Falls", "Fort Aguada"],
    },
    "jaipur": {
        "region": "Asia",
        "weather": "dry and royal",
        "highlights": ["Amber Fort", "Hawa Mahal", "City Palace", "Jantar Mantar", "Jal Mahal"],
    },
    "kerala": {
        "region": "Asia",
        "weather": "lush and tropical",
        "highlights": ["Alleppey Backwaters", "Munnar Tea Gardens", "Fort Kochi", "Varkala Beach", "Periyar Wildlife Sanctuary"],
    },
    "agra": {
        "region": "Asia",
        "weather": "warm and historical",
        "highlights": ["Taj Mahal", "Agra Fort", "Mehtab Bagh", "Fatehpur Sikri", "Itimad-ud-Daulah"],
    },
}

DESTINATION_OPTIONS = [destination.title() for destination in DESTINATION_TEMPLATES.keys()]

TRAVEL_TYPE_DESCRIPTIONS = {
    "Adventure": "A bold, active itinerary full of exploration and unforgettable experiences.",
    "Relaxation": "A calm, slow-paced trip with room for downtime, comfort, and relaxation.",
    "Culture": "A culturally rich itinerary focused on museums, heritage sites, and local traditions.",
    "Family": "A family-friendly travel plan with attractions for all ages and practical pacing.",
    "Romantic": "A romantic journey built around memorable moments, scenic settings, and special experiences.",
    "Business": "A streamlined itinerary that balances productive meetings with a few local discoveries.",
}

INTEREST_ACTIVITIES = {
    "Food": ["local food tour", "chef-led cooking class", "gourmet dinner experience", "street food market visit"],
    "Culture": ["museum visit", "historic neighborhood walk", "local heritage tour", "cultural performance experience"],
    "Nature": ["scenic hike", "botanical garden walk", "national park visit", "sunset waterfront stroll"],
    "History": ["heritage site tour", "historic museum visit", "walking tour of landmarks", "ancient ruins exploration"],
    "Shopping": ["local market visit", "shopping district tour", "artisan boutique browsing", "souvenir hunt"],
    "Beaches": ["sunset beach time", "snorkeling excursion", "coastal boardwalk", "relaxing by the shore"],
    "Nightlife": ["trendy rooftop bar", "live music venue", "evening food market", "downtown nightlife walk"],
    "Art": ["art gallery visit", "street art walk", "creative workshop", "modern museum stop"],
    "Wellness": ["spa afternoon", "yoga or meditation session", "thermal baths visit", "wellness retreat experience"],
    "Wildlife": ["wildlife sanctuary visit", "animal rescue tour", "birdwatching outing", "nature conservation experience"],
    "Markets": ["local farmers market", "artisan craft fair", "outdoor plaza shopping", "flavorful market tasting"],
}

HOTEL_STYLES = {
    "Budget": {
        "description": "Clean, comfortable stays with essential amenities and great value.",
        "price_range": "60-120 USD/night",
    },
    "Mid-range": {
        "description": "Stylish hotels with reliable comfort, good location, and local personality.",
        "price_range": "120-220 USD/night",
    },
    "Luxury": {
        "description": "Premium hotels offering upscale comfort, concierge service, and refined style.",
        "price_range": "220-450 USD/night",
    },
}

WEATHER_TIPS = {
    "winter": "Pack layers, check for local rain or snowfall, and keep an indoor backup plan ready.",
    "spring": "Expect mild weather, spring blooms, and occasional showers.",
    "summer": "Stay hydrated, embrace longer days, and plan midday breaks if it gets warm.",
    "autumn": "Enjoy crisp air, colorful scenery, and cooler evenings with a light jacket.",
}

BEST_PLACE_TAGS = {
    "Adventure": ["high-energy local experiences", "scenic hikes", "active day trips"],
    "Relaxation": ["quiet hideaways", "spa retreats", "easy scenic spots"],
    "Culture": ["museum districts", "historic neighborhoods", "iconic landmarks"],
    "Family": ["interactive attractions", "easy-paced sightseeing", "kid-friendly outings"],
    "Romantic": ["sunset viewpoints", "charming cafes", "intimate evening spots"],
    "Business": ["efficient transit hubs", "central neighborhoods", "professional meeting areas"],
}

OPENAI_MODEL = "gpt-3.5-turbo"
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
INR_EXCHANGE_RATE = 83

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "AIzaSyD1u4E2miSHHItqpLMhh_lzQGAGavy_SNI")

DEPARTURE_REGIONS = [
    "Delhi",
    "Mumbai",
    "Bangalore",
    "Chennai",
    "Kolkata",
    "Hyderabad",
    "Goa",
    "Ahmedabad",
]

FLIGHT_COSTS = {
    "Delhi": {
        "Europe": 950,
        "Asia": 450,
        "North America": 1100,
        "Australia": 1380,
        "Latin America": 1600,
        "Middle East": 520,
        "Africa": 980,
    },
    "Mumbai": {
        "Europe": 980,
        "Asia": 420,
        "North America": 1150,
        "Australia": 1350,
        "Latin America": 1620,
        "Middle East": 540,
        "Africa": 1020,
    },
    "Bangalore": {
        "Europe": 1020,
        "Asia": 390,
        "North America": 1180,
        "Australia": 1180,
        "Latin America": 1680,
        "Middle East": 580,
        "Africa": 1060,
    },
    "Chennai": {
        "Europe": 1010,
        "Asia": 420,
        "North America": 1230,
        "Australia": 1210,
        "Latin America": 1700,
        "Middle East": 600,
        "Africa": 1080,
    },
    "Kolkata": {
        "Europe": 1090,
        "Asia": 430,
        "North America": 1240,
        "Australia": 1310,
        "Latin America": 1750,
        "Middle East": 620,
        "Africa": 1120,
    },
    "Hyderabad": {
        "Europe": 995,
        "Asia": 410,
        "North America": 1160,
        "Australia": 1270,
        "Latin America": 1660,
        "Middle East": 560,
        "Africa": 1010,
    },
    "Goa": {
        "Europe": 1025,
        "Asia": 460,
        "North America": 1210,
        "Australia": 1320,
        "Latin America": 1720,
        "Middle East": 610,
        "Africa": 1100,
    },
    "Ahmedabad": {
        "Europe": 1010,
        "Asia": 420,
        "North America": 1185,
        "Australia": 1285,
        "Latin America": 1690,
        "Middle East": 580,
        "Africa": 1040,
    },
}

HOTEL_DATASET = {
    "paris": [
        {
            "name": "Hotel Le Belleville",
            "type": "Budget",
            "rating": "3.8",
            "neighborhood": "Montmartre",
            "price_range": "90-140 USD/night",
            "description": "Cozy boutique hotel with quick access to the city’s top landmarks.",
        },
        {
            "name": "Eiffel Comfort Suites",
            "type": "Mid-range",
            "rating": "4.4",
            "neighborhood": "7th arrondissement",
            "price_range": "170-220 USD/night",
            "description": "Comfortable rooms near the Eiffel Tower and riverwalk dining.",
        },
        {
            "name": "Palais de Paris Hotel",
            "type": "Luxury",
            "rating": "4.9",
            "neighborhood": "Champs-Élysées",
            "price_range": "320-450 USD/night",
            "description": "Upscale stay with premium amenities and concierge service.",
        },
    ],
    "tokyo": [
        {
            "name": "Asakusa Guesthouse",
            "type": "Budget",
            "rating": "4.0",
            "neighborhood": "Asakusa",
            "price_range": "70-110 USD/night",
            "description": "Simple, efficient lodging near historic temples and markets.",
        },
        {
            "name": "Shibuya Central Hotel",
            "type": "Mid-range",
            "rating": "4.5",
            "neighborhood": "Shibuya",
            "price_range": "150-210 USD/night",
            "description": "Modern rooms in the heart of Tokyo nightlife and shopping.",
        },
        {
            "name": "Imperial Tokyo Palace",
            "type": "Luxury",
            "rating": "5.0",
            "neighborhood": "Marunouchi",
            "price_range": "330-470 USD/night",
            "description": "A luxury landmark hotel with refined Japanese hospitality.",
        },
    ],
    "new york": [
        {
            "name": "Midtown Guest Suites",
            "type": "Budget",
            "rating": "3.9",
            "neighborhood": "Midtown",
            "price_range": "95-145 USD/night",
            "description": "Affordable rooms with easy subway access to major sites.",
        },
        {
            "name": "Chelsea City Suites",
            "type": "Mid-range",
            "rating": "4.4",
            "neighborhood": "Chelsea",
            "price_range": "180-240 USD/night",
            "description": "Stylish accommodation close to art districts and dining.",
        },
        {
            "name": "Tribeca Signature Hotel",
            "type": "Luxury",
            "rating": "4.8",
            "neighborhood": "Tribeca",
            "price_range": "340-520 USD/night",
            "description": "High-end rooms with exclusive service and skyline views.",
        },
    ],
    "bali": [
        {
            "name": "Kuta Beach Lodge",
            "type": "Budget",
            "rating": "4.2",
            "neighborhood": "Kuta",
            "price_range": "55-95 USD/night",
            "description": "Relaxed beachfront lodging perfect for a tropical budget stay.",
        },
        {
            "name": "Canggu Retreat Hotel",
            "type": "Mid-range",
            "rating": "4.6",
            "neighborhood": "Canggu",
            "price_range": "130-190 USD/night",
            "description": "Comfortable rooms with wellness amenities and easy beach access.",
        },
        {
            "name": "Uluwatu Cliff Resort",
            "type": "Luxury",
            "rating": "4.9",
            "neighborhood": "Uluwatu",
            "price_range": "280-420 USD/night",
            "description": "A premium resort with ocean views and upscale spa facilities.",
        },
    ],
    "rome": [
        {
            "name": "Colosseum Stay",
            "type": "Budget",
            "rating": "4.1",
            "neighborhood": "Monti",
            "price_range": "80-125 USD/night",
            "description": "Classic Roman lodging minutes from the Colosseum and cafes.",
        },
        {
            "name": "Vatican Comfort Hotel",
            "type": "Mid-range",
            "rating": "4.5",
            "neighborhood": "Prati",
            "price_range": "160-215 USD/night",
            "description": "Quiet rooms with easy access to the Vatican and Old Rome.",
        },
        {
            "name": "Imperial Rome Palace",
            "type": "Luxury",
            "rating": "4.9",
            "neighborhood": "Historic Centre",
            "price_range": "330-480 USD/night",
            "description": "Elegant suites with exceptional service and historic charm.",
        },
    ],
    "london": [
        {
            "name": "Southbank Hostel",
            "type": "Budget",
            "rating": "4.0",
            "neighborhood": "South Bank",
            "price_range": "85-130 USD/night",
            "description": "Budget-friendly accommodation near riverside attractions.",
        },
        {
            "name": "Kensington Garden Hotel",
            "type": "Mid-range",
            "rating": "4.5",
            "neighborhood": "Kensington",
            "price_range": "170-235 USD/night",
            "description": "Comfortable rooms near museums and garden walks.",
        },
        {
            "name": "Westminster Grand Hotel",
            "type": "Luxury",
            "rating": "4.8",
            "neighborhood": "Westminster",
            "price_range": "350-520 USD/night",
            "description": "Premium suites with classic London service steps from Parliament.",
        },
    ],
    "delhi": [
        {
            "name": "Heritage Gate Hotel",
            "type": "Budget",
            "rating": "4.1",
            "neighborhood": "Paharganj",
            "price_range": "60-100 USD/night",
            "description": "Affordable stay close to Connaught Place and railway access.",
        },
        {
            "name": "Lotus Premier Suites",
            "type": "Mid-range",
            "rating": "4.5",
            "neighborhood": "South Delhi",
            "price_range": "130-190 USD/night",
            "description": "Comfortable rooms with good dining options and city access.",
        },
        {
            "name": "Imperial Delhi Hotel",
            "type": "Luxury",
            "rating": "4.9",
            "neighborhood": "Central Delhi",
            "price_range": "280-420 USD/night",
            "description": "Luxury heritage property near India Gate and upscale restaurants.",
        },
    ],
    "mumbai": [
        {
            "name": "Seaside Budget Inn",
            "type": "Budget",
            "rating": "4.0",
            "neighborhood": "Colaba",
            "price_range": "70-115 USD/night",
            "description": "Simple coastal lodging with easy access to Gateway of India.",
        },
        {
            "name": "Marine Drive Suites",
            "type": "Mid-range",
            "rating": "4.4",
            "neighborhood": "Marine Drive",
            "price_range": "155-225 USD/night",
            "description": "Comfortable suites in a prime location, close to nightlife.",
        },
        {
            "name": "Mumbai Grand Resort",
            "type": "Luxury",
            "rating": "4.8",
            "neighborhood": "South Mumbai",
            "price_range": "340-520 USD/night",
            "description": "Upscale hotel with premium amenities and bay views.",
        },
    ],
    "goa": [
        {
            "name": "Sunset Beach Lodge",
            "type": "Budget",
            "rating": "4.2",
            "neighborhood": "Calangute",
            "price_range": "50-90 USD/night",
            "description": "Beachfront budget lodging perfect for a relaxed stay.",
        },
        {
            "name": "Coconut Grove Hotel",
            "type": "Mid-range",
            "rating": "4.5",
            "neighborhood": "Baga",
            "price_range": "120-180 USD/night",
            "description": "Comfortable rooms near the beach and Dining Street.",
        },
        {
            "name": "Goa Ocean Resort",
            "type": "Luxury",
            "rating": "4.9",
            "neighborhood": "Anjuna",
            "price_range": "270-420 USD/night",
            "description": "Luxury resort with sea views, spa, and private beach access.",
        },
    ],
    "jaipur": [
        {
            "name": "Pink City Hostel",
            "type": "Budget",
            "rating": "4.1",
            "neighborhood": "Bapu Bazaar",
            "price_range": "55-95 USD/night",
            "description": "Budget-friendly lodging near local markets and eateries.",
        },
        {
            "name": "Amber Royal Suites",
            "type": "Mid-range",
            "rating": "4.5",
            "neighborhood": "Civil Lines",
            "price_range": "125-185 USD/night",
            "description": "Comfortable stay with easy access to Amber Fort and the city.",
        },
        {
            "name": "Jaipur Palace Hotel",
            "type": "Luxury",
            "rating": "4.8",
            "neighborhood": "Old City",
            "price_range": "290-450 USD/night",
            "description": "A royal experience close to historic palaces and forts.",
        },
    ],
    "kerala": [
        {
            "name": "Backwater Retreat",
            "type": "Budget",
            "rating": "4.2",
            "neighborhood": "Alleppey",
            "price_range": "55-95 USD/night",
            "description": "Budget stay near the famous backwaters and houseboat launches.",
        },
        {
            "name": "Spice Garden Hotel",
            "type": "Mid-range",
            "rating": "4.7",
            "neighborhood": "Munnar",
            "price_range": "140-200 USD/night",
            "description": "Comfortable hillside lodging surrounded by tea gardens.",
        },
        {
            "name": "Kerala Luxe Resort",
            "type": "Luxury",
            "rating": "4.9",
            "neighborhood": "Kochi",
            "price_range": "310-470 USD/night",
            "description": "Luxury resort with wellness treatments and tropical views.",
        },
    ],
    "agra": [
        {
            "name": "Taj View Hostel",
            "type": "Budget",
            "rating": "4.1",
            "neighborhood": "Taj Ganj",
            "price_range": "60-100 USD/night",
            "description": "Affordable stay close to the Taj Mahal and markets.",
        },
        {
            "name": "Mughal Comfort Hotel",
            "type": "Mid-range",
            "rating": "4.5",
            "neighborhood": "Civil Lines",
            "price_range": "130-190 USD/night",
            "description": "Comfortable hotel with easy access to Agra Fort and city attractions.",
        },
        {
            "name": "Agra Palace Resort",
            "type": "Luxury",
            "rating": "4.8",
            "neighborhood": "Shahganj",
            "price_range": "280-430 USD/night",
            "description": "Luxury resort with premium service and garden views.",
        },
    ],
    "default": [
        {
            "name": "Travel Comfort Lodge",
            "type": "Budget",
            "rating": "4.0",
            "neighborhood": "Central",
            "price_range": "70-120 USD/night",
            "description": "Reliable budget lodging with easy city access.",
        },
        {
            "name": "Urban Comfort Suites",
            "type": "Mid-range",
            "rating": "4.4",
            "neighborhood": "City Center",
            "price_range": "140-220 USD/night",
            "description": "Well-priced rooms in a convenient urban neighborhood.",
        },
        {
            "name": "Grand Escape Resort",
            "type": "Luxury",
            "rating": "4.9",
            "neighborhood": "Prime District",
            "price_range": "290-460 USD/night",
            "description": "Luxury resort-style accommodations with premium facilities.",
        },
    ],
}


def normalize_destination(destination: str) -> str:
    return destination.strip().lower()


def generate_download_note(
    destination: str,
    departure_region: str,
    start_date: date,
    end_date: date,
    budget: int,
    days: int,
    travel_label: str,
    interests: list[str],
    travel_style: str,
    summary: str,
    budget_data: dict,
    hotels: list[dict[str, str]],
    itinerary: list[dict[str, str]],
    top_places: list[str],
    ai_recommendation: str | None,
) -> str:
    note = [
        f"TravelAI Plan for {destination.title()}",
        "".join(["\n", f"Departure city: {departure_region}", f"Travel dates: {start_date.isoformat()} to {end_date.isoformat()}", f"Duration: {days} days", f"Budget: {budget} INR", f"Travel style: {travel_label}", f"Interests: {', '.join(interests) if interests else 'None'}", "", "Summary:", summary, "", "Budget Breakdown:", f"Total: {budget_data['total']} INR", f"Flight: {budget_data['flight']} INR", f"Hotel: {budget_data['hotel']} INR", f"Food: {budget_data['food']} INR", f"Activities: {budget_data['activities']} INR", f"Ground transport: {budget_data['transport']} INR", "", "Hotel Recommendations:"])
    ]
    for hotel in hotels:
        note.extend([
            f"- {hotel['name']} ({hotel['type']}) | {hotel['estimate']} | {hotel['neighborhood']}",
            f"  {hotel['description']}",
        ])
    note.append("\nItinerary:")
    for day_plan in itinerary:
        note.extend([f"Day {day_plan['day']}: {day_plan['headline']}", f"  {day_plan['agenda']}"])
    note.append("\nTop places to visit:")
    note.append(", ".join(top_places))
    if ai_recommendation:
        note.extend(["", "AI-enhanced recommendation:", ai_recommendation])
    return "\n".join(note)


def build_weather_insight(destination: str, date: datetime) -> str:
    destination_key = normalize_destination(destination)
    month = date.month
    if destination_key in DESTINATION_TEMPLATES:
        flavor = DESTINATION_TEMPLATES[destination_key]["weather"]
        return f"For {destination.title()}, expect {flavor}. {WEATHER_TIPS[get_season(month)]}"

    return f"For {destination.title()}, the climate can vary by season. {WEATHER_TIPS[get_season(month)]}"


def get_season(month: int) -> str:
    if month in (12, 1, 2):
        return "winter"
    if month in (3, 4, 5):
        return "spring"
    if month in (6, 7, 8):
        return "summer"
    return "autumn"


def estimate_budget(
    destination: str,
    days: int,
    travel_style: str,
    interests: list[str],
    departure_city: str,
) -> dict:
    base_per_day = {
        "Budget": 80,
        "Mid-range": 160,
        "Luxury": 300,
    }[travel_style]

    interest_factor = 1 + (len(interests) * 0.04)
    destination_key = normalize_destination(destination)
    dest_region = DESTINATION_TEMPLATES.get(destination_key, {}).get("region", "Asia")
    regional_multiplier = 1.0
    if destination_key in ("delhi", "mumbai", "jaipur", "agra", "kerala", "goa"):
        regional_multiplier = 1.0
    else:
        regional_multiplier = 1.1

    flight_base = FLIGHT_COSTS.get(departure_city, {}).get(dest_region, 450)
    travel_factor = {
        "Budget": 0.98,
        "Mid-range": 1.0,
        "Luxury": 1.1,
    }[travel_style]
    flight = round(flight_base * travel_factor * INR_EXCHANGE_RATE)

    hotel = base_per_day * days * 0.45 * regional_multiplier * INR_EXCHANGE_RATE
    food = base_per_day * days * 0.25 * INR_EXCHANGE_RATE
    activities = base_per_day * days * 0.20 * interest_factor * INR_EXCHANGE_RATE
    transport = round(base_per_day * days * 0.10 * regional_multiplier * INR_EXCHANGE_RATE)
    total = round(hotel + food + activities + transport + flight)

    return {
        "total": total,
        "flight": flight,
        "hotel": round(hotel),
        "food": round(food),
        "activities": round(activities),
        "transport": transport,
        "per_day": round(total / days),
    }


def get_openai_recommendation(
    destination: str,
    days: int,
    travel_type: list[str],
    interests: list[str],
    budget: int,
    travel_style: str,
    start_date: date,
    departure_region: str,
    openai_key: str = "",
) -> str:
    try:
        import openai
    except ImportError:
        return (
            "OpenAI integration is available, but the package is not installed. "
            "Install it with `pip install openai` to enable richer AI-powered recommendations."
        )

    api_key = openai_key or OPENAI_API_KEY or os.getenv("OPENAI_API_KEY", "")
    if not api_key:
        return (
            "OpenAI API key not found. Enter your key or set `OPENAI_API_KEY` in your environment to enable AI-powered suggestions."
        )

    openai.api_key = api_key
    travel_type_label = ", ".join(travel_type) if isinstance(travel_type, list) else travel_type
    prompt = (
        f"You are a travel planner assistant. Create a personalized travel summary for a trip to {destination.title()} "
        f"starting on {start_date.isoformat()} for {days} days. The traveler departs from {departure_region}, wants {travel_type_label.lower()} travel, "
        f"prefers {travel_style.lower()} accommodation, has a budget of {budget} INR, and is interested in {', '.join(interests) if interests else 'a broad range of experiences'}. "
        "Include a concise day-by-day recommendation, hotel guidance, budget insight, estimated flight and local transport costs, expected weather considerations, and top places to visit. "
        "Present the response as a clear travel briefing with action items the user can follow."
    )

    try:
        completion = openai.ChatCompletion.create(
            model=OPENAI_MODEL,
            messages=[
                {"role": "system", "content": "You are an expert travel planning assistant."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.8,
            max_tokens=520,
        )
        return completion.choices[0].message.content.strip()
    except Exception as exc:
        return f"AI recommendation could not be generated: {exc}"


def convert_price_to_inr(price_range: str) -> str:
    if "USD" not in price_range:
        return price_range
    rate = INR_EXCHANGE_RATE
    parts = price_range.replace("USD", "").replace("/night", "").strip().split("-")
    try:
        low = int(parts[0].strip())
        high = int(parts[1].strip())
        return f"{low * rate:,}-{high * rate:,} INR/night"
    except Exception:
        return price_range.replace("USD", "INR")


def create_hotel_recommendations(destination: str, travel_style: str) -> list[dict[str, str]]:
    destination_key = normalize_destination(destination)
    hotels = HOTEL_DATASET.get(destination_key, HOTEL_DATASET["default"])
    filtered = [hotel for hotel in hotels if hotel["type"] == travel_style]
    if not filtered:
        filtered = hotels

    favorites = DESTINATION_TEMPLATES.get(destination_key, {}).get("highlights", [])
    recommendations = []
    for hotel in filtered[:3]:
        description = hotel["description"]
        if favorites:
            description += f" Close to {favorites[0]} and the best local experiences."
        recommendations.append(
            {
                "name": hotel["name"],
                "type": hotel["type"],
                "description": description,
                "estimate": convert_price_to_inr(hotel["price_range"]),
                "rating": hotel["rating"],
                "neighborhood": hotel["neighborhood"],
            }
        )

    return recommendations


def generate_itinerary(destination: str, days: int, travel_type: list[str], interests: list[str]) -> list[dict[str, str]]:
    destination_key = normalize_destination(destination)
    highlights = DESTINATION_TEMPLATES.get(destination_key, {}).get("highlights", [])
    itinerary = []
    interest_pool = interests if interests else ["Culture", "Food", "Nature"]
    travel_label = ", ".join(travel_type) if isinstance(travel_type, list) else travel_type

    for day in range(1, days + 1):
        day_activities = []
        theme = interest_pool[(day - 1) % len(interest_pool)]
        primary = INTEREST_ACTIVITIES.get(theme, [])
        random.shuffle(primary)

        day_activities.append(f"Start the day with {primary[0]}.")
        if day == 1 and highlights:
            day_activities.append(f"Visit {highlights[0]} for an iconic first-day experience.")
        elif len(highlights) > day:
            day_activities.append(f"Explore {highlights[day]} for another must-see highlight.")
        else:
            day_activities.append(f"Discover a trusted local spot that fits your {theme.lower()} interest.")

        if len(primary) > 1:
            day_activities.append(f"Enjoy a relaxed evening with {primary[1]}.")

        itinerary.append(
            {
                "day": day,
                "headline": f"Day {day}: {theme} + {travel_label}",
                "agenda": " ".join(day_activities),
            }
        )

    return itinerary


def suggest_top_places(destination: str, travel_type: list[str], interests: list[str]) -> list[str]:
    destination_key = normalize_destination(destination)
    core = DESTINATION_TEMPLATES.get(destination_key, {}).get("highlights", [])
    matched = []

    if interests:
        for interest in interests:
            activities = INTEREST_ACTIVITIES.get(interest, [])
            if activities:
                matched.append(activities[0].title())

    if core:
        matched.extend(core[:4])

    if isinstance(travel_type, list):
        for tt in travel_type:
            matched.extend(BEST_PLACE_TAGS.get(tt, []))
    else:
        matched.extend(BEST_PLACE_TAGS.get(travel_type, []))
    unique = []
    for place in matched:
        if place not in unique:
            unique.append(place)
    return unique[:8]


def make_profile_summary(
    destination: str,
    budget: int,
    days: int,
    travel_type: list[str],
    interests: list[str],
    departure_region: str,
) -> str:
    travel_label = ", ".join(travel_type) if isinstance(travel_type, list) else travel_type
    interest_list = ", ".join(interests) if interests else "a broad range of experiences"
    return (
        f"Based on your preference for {travel_label.lower()} travel from {departure_region} to {destination.title()}, with a {budget} INR budget over {days} days, "
        f"I recommend a balanced itinerary focused on {interest_list}. This plan blends local highlights, personalized activities, and smart budgeting recommendations."
    )


def generate_download_note(
    destination: str,
    departure_region: str,
    start_date: date,
    end_date: date,
    budget: int,
    days: int,
    travel_label: str,
    interests: list[str],
    travel_style: str,
    summary: str,
    budget_data: dict,
    hotels: list[dict[str, str]],
    itinerary: list[dict[str, str]],
    top_places: list[str],
    ai_recommendation: str | None,
) -> str:
    lines = [
        f"TravelAI Trip Plan for {destination.title()}",
        f"Departure city: {departure_region}",
        f"Travel dates: {start_date.isoformat()} to {end_date.isoformat()}",
        f"Duration: {days} days",
        f"Budget: {budget} INR",
        f"Travel style: {travel_label}",
        f"Interests: {', '.join(interests) if interests else 'None'}",
        "",
        "Summary:",
        summary,
        "",
        "Budget breakdown:",
        f"  Total: {budget_data['total']} INR",
        f"  Flight: {budget_data['flight']} INR",
        f"  Hotel: {budget_data['hotel']} INR",
        f"  Food: {budget_data['food']} INR",
        f"  Activities: {budget_data['activities']} INR",
        f"  Ground transport: {budget_data['transport']} INR",
        "",
        "Hotel recommendations:",
    ]
    for hotel in hotels:
        lines.extend([
            f"- {hotel['name']} ({hotel['type']}) | {hotel['estimate']} | {hotel['neighborhood']}",
            f"  {hotel['description']}",
        ])
    lines.append("")
    lines.append("Itinerary:")
    for day_plan in itinerary:
        lines.extend([
            f"Day {day_plan['day']}: {day_plan['headline']}",
            f"  {day_plan['agenda']}",
        ])
    lines.append("")
    lines.append("Top places to visit:")
    lines.append(", ".join(top_places))
    if ai_recommendation:
        lines.extend(["", "AI-enhanced recommendations:", ai_recommendation])
    return "\n".join(lines)


def main():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Playfair+Display:wght@700&display=swap');
        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
        }
        .stApp {
            background: linear-gradient(180deg, rgba(4, 32, 22, 0.72), rgba(4, 32, 22, 0.72)), url('https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=1600&q=80');
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
            min-height: 100vh;
        }
        #MainMenu, footer, header { visibility: hidden; }
        .hero {
            text-align: center;
            padding: 3rem 1rem 2rem;
        }
        .hero h1 {
            font-family: 'Playfair Display', serif;
            font-size: 3.4rem;
            font-weight: 700;
            background: linear-gradient(90deg, #6ee7b7, #facc15, #22c55e);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 0.4rem;
        }
        .hero p {
            color: rgba(226,232,240,0.85);
            font-size: 1.05rem;
            font-weight: 300;
            margin-top: 0;
        }
        .glass-card {
            background: rgba(255,255,255,0.08);
            backdrop-filter: blur(18px);
            -webkit-backdrop-filter: blur(18px);
            border: 1px solid rgba(110,231,183,0.15);
            border-radius: 20px;
            padding: 2rem 2.2rem;
            margin-bottom: 1.5rem;
            box-shadow: 0 10px 40px rgba(0,64,27,0.28);
        }
        .glass-card h3 {
            color: #a3e635;
            font-size: 1.1rem;
            font-weight: 600;
            letter-spacing: 0.06em;
            text-transform: uppercase;
            margin-bottom: 1.2rem;
        }
        .metric-row {
            display: flex;
            gap: 1rem;
            flex-wrap: wrap;
            justify-content: space-between;
            margin: 1.5rem 0;
        }
        .metric-chip {
            background: rgba(255,255,255,0.08);
            border: 1px solid rgba(255,255,255,0.15);
            border-radius: 14px;
            padding: 1rem 1.6rem;
            text-align: center;
            min-width: 140px;
            flex: 1;
        }
        .metric-chip .label {
            color: rgba(226,232,240,0.65);
            font-size: 0.72rem;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            margin-bottom: 0.3rem;
        }
        .metric-chip .value {
            color: #fff;
            font-size: 1.6rem;
            font-weight: 700;
            line-height: 1;
        }
        .metric-chip .unit {
            color: rgba(226,232,240,0.55);
            font-size: 0.78rem;
            margin-top: 0.2rem;
        }
        label { color: rgba(226,232,240,0.85) !important; font-size: 0.88rem !important; }
        div[data-testid="stNumberInput"] input,
        div[data-testid="stSelectbox"] div,
        div[data-testid="stDateInput"] input,
        div[data-testid="stTextInput"] input {
            background: rgba(255,255,255,0.08) !important;
            border: 1px solid rgba(255,255,255,0.15) !important;
            border-radius: 10px !important;
            color: white !important;
        }
        div[data-testid="stButton"] > button {
            width: 100%;
            padding: 0.85rem 2rem;
            background: linear-gradient(90deg, #4ade80, #16a34a);
            color: #0f172a;
            font-family: 'Inter', sans-serif;
            font-size: 1rem;
            font-weight: 700;
            letter-spacing: 0.04em;
            border: none;
            border-radius: 12px;
            cursor: pointer;
            transition: all 0.25s ease;
            box-shadow: 0 4px 20px rgba(34,197,94,0.3);
        }
        div[data-testid="stButton"] > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 28px rgba(34,197,94,0.45);
        }
        .fancy-divider {
            height: 2px;
            background: linear-gradient(90deg, transparent, #f97316 60%, transparent);
            border: none;
            margin: 2rem 0;
        }
        .result-box {
            background: rgba(255,255,255,0.04);
            border: 1px solid rgba(255,255,255,0.10);
            border-radius: 16px;
            padding: 2rem 2.4rem;
            color: rgba(226,232,240,0.95);
            line-height: 1.8;
            font-size: 0.95rem;
        }
        .result-box h2,
        .result-box h3 { color: #a3e635; }
        .result-box strong { color: #4ade80; }
        .result-box ul { padding-left: 1.4rem; }
        .result-box li { margin-bottom: 0.3rem; }
        .section-tag {
            display: inline-block;
            background: linear-gradient(90deg,#f97316 10%,#fb7185 90%);
            border: 1px solid rgba(249,115,22,0.25);
            color: #fbbf24;
            font-size: 0.75rem;
            font-weight: 600;
            letter-spacing: 0.12em;
            text-transform: uppercase;
            padding: 0.3rem 0.9rem;
            border-radius: 50px;
            margin-bottom: 1rem;
        }
        .footer {
            text-align: center;
            color: rgba(226,232,240,0.35);
            font-size: 0.78rem;
            padding: 2rem 0 1rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="hero">
            <h1>✈️ TravelAI</h1>
            <p>Personalised India travel planning — generate itinerary, hotels, budget and weather guidance in one place.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="glass-card"><h3>📋 Trip details</h3>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        destination = st.selectbox("Destination", DESTINATION_OPTIONS, index=0)
        departure_region = st.selectbox("Departure city", DEPARTURE_REGIONS, index=0)
        start_date = st.date_input("Planned start date", value=datetime.now().date())
        end_date = st.date_input(
            "Planned end date", value=datetime.now().date() + timedelta(days=4), min_value=start_date
        )
    with col2:
        budget = st.number_input("Total budget (INR)", min_value=2000, value=150000, step=1000)
        travel_type = st.multiselect(
            "Travel type",
            list(TRAVEL_TYPE_DESCRIPTIONS.keys()),
            default=["Relaxation"],
        )
        interests = st.multiselect(
            "Interests",
            list(INTEREST_ACTIVITIES.keys()),
            default=["Food", "Culture", "Nature"],
        )
        travel_style = st.radio("Preferred hotel style", list(HOTEL_STYLES.keys()), index=1)
    st.markdown('</div>', unsafe_allow_html=True)

    days = (end_date - start_date).days + 1
    if not travel_type:
        travel_type = ["Relaxation"]

    st.markdown(
        f"""
        <div class="metric-row">
            <div class="metric-chip">
                <div class="label">Trip length</div>
                <div class="value">{days}</div>
                <div class="unit">days</div>
            </div>
            <div class="metric-chip">
                <div class="label">Travel style</div>
                <div class="value">{', '.join(travel_type)}</div>
                <div class="unit">chosen style</div>
            </div>
            <div class="metric-chip">
                <div class="label">Budget</div>
                <div class="value">{budget} INR</div>
                <div class="unit">total</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<hr class="fancy-divider">', unsafe_allow_html=True)
    if not destination.strip():
        st.warning("Please enter a destination to generate your travel plan.")
        return

    generate = st.button("✨ Generate travel plan")

    if generate:
        summary = make_profile_summary(destination, budget, days, travel_type, interests, departure_region)
        weather_summary = build_weather_insight(destination, start_date)
        budget_data = estimate_budget(destination, days, travel_style, interests, departure_region)
        hotels = create_hotel_recommendations(destination, travel_style)
        itinerary = generate_itinerary(destination, days, travel_type, interests)
        top_places = suggest_top_places(destination, travel_type, interests)
        ai_recommendation = None

        st.markdown('<div class="glass-card"><h3>🧭 Trip overview</h3>', unsafe_allow_html=True)
        st.write(summary)
        st.markdown(
            f"<p style='color:rgba(226,232,240,0.75); margin-top:1rem;'>Departure: {departure_region} · Dates: {start_date.isoformat()} → {end_date.isoformat()} · Duration: {days} days</p>",
            unsafe_allow_html=True,
        )
        st.markdown('</div>', unsafe_allow_html=True)

        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown('<div class="glass-card"><h3>🗺️ Personalized itinerary</h3>', unsafe_allow_html=True)
            for day_plan in itinerary:
                st.markdown(f"**{day_plan['headline']}**")
                st.write(day_plan["agenda"])
            st.markdown('</div>', unsafe_allow_html=True)

        with col2:
            st.markdown('<div class="glass-card"><h3>☀️ Weather & budget</h3>', unsafe_allow_html=True)
            st.markdown(f"**Weather insight:** {weather_summary}")
            st.markdown(f"**Estimated trip cost:** **{budget_data['total']} USD**")
            st.markdown(f"Flight: {budget_data['flight']} USD")
            st.markdown(f"Hotel: {budget_data['hotel']} USD")
            st.markdown(f"Food: {budget_data['food']} USD")
            st.markdown(f"Activities: {budget_data['activities']} USD")
            st.markdown(f"Ground transport: {budget_data['transport']} USD")
            st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="glass-card"><h3>🏨 Hotel recommendations</h3>', unsafe_allow_html=True)
        for hotel in hotels:
            st.markdown(f"**{hotel['name']}** — {hotel['type']} ({hotel.get('rating', 'N/A')}★)")
            st.write(hotel["description"])
            st.caption(f"Estimated nightly cost: {hotel['estimate']} · Neighborhood: {hotel.get('neighborhood', 'N/A')}")
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="glass-card"><h3>⭐ Best places to visit</h3>', unsafe_allow_html=True)
        st.write(", ".join(top_places))
        st.markdown('</div>', unsafe_allow_html=True)

        if ai_recommendation:
            st.markdown('<div class="glass-card"><h3>🤖 AI-enhanced recommendations</h3>', unsafe_allow_html=True)
            st.write(ai_recommendation)
            st.markdown('</div>', unsafe_allow_html=True)

        download_text = generate_download_note(
            destination,
            departure_region,
            start_date,
            end_date,
            budget,
            days,
            ", ".join(travel_type),
            interests,
            travel_style,
            summary,
            budget_data,
            hotels,
            itinerary,
            top_places,
            ai_recommendation,
        )
        st.download_button(
            label="⬇️ Download your travel plan",
            data=download_text,
            file_name=f"TravelAI_Plan_{destination.replace(' ', '_')}.txt",
            mime="text/plain",
        )

        st.markdown('<hr class="fancy-divider">', unsafe_allow_html=True)
        st.markdown('<div class="result-box">', unsafe_allow_html=True)
        st.markdown('<h3>Travel intelligence notes</h3>', unsafe_allow_html=True)
        st.markdown(
            f"<ul><li>Personalize each day with a mix of {', '.join(interests)}.</li>" if interests else "<ul><li>Personalize each day with a balanced mix of sightseeing and downtime.</li>"
            + "<li>Choose one high-priority attraction each day and leave room for unexpected discoveries.</li>"
            + "<li>Book accommodation early for the best rates in popular destinations.</li>"
            + "<li>Check local weather on your travel dates and adapt your packing list.</li></ul>",
            unsafe_allow_html=True,
        )
        st.markdown('</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()
