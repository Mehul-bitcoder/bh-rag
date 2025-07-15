#!/usr/bin/env python3
"""
Test script for Beautiful Homes by Asian Paints custom prompts and query classification
"""

from smart_agent import (
    BeautifulHomesProductSearchTool,
    test_beautiful_homes_query_classification,
)


def test_beautiful_homes_prompts():
    """Test different types of Beautiful Homes queries and their expected responses"""

    print("🏠 Testing Beautiful Homes by Asian Paints Custom Prompts")
    print("=" * 70)

    # Test query classification
    test_beautiful_homes_query_classification()

    print("\n" + "=" * 70)
    print("📝 BEAUTIFUL HOMES PROMPT EXAMPLES")
    print("=" * 70)

    # Example queries for each type
    example_queries = {
        "budget": [
            "What's the cost of a modular kitchen?",
            "Budget calculator for home interiors",
            "Modular kitchen price range",
            "How much does a wardrobe cost?",
            "Affordable interior design options",
        ],
        "consultation": [
            "How do I book a consultation?",
            "Visit store for bathroom renovation",
            "3D visualization services",
            "Beautiful Homes consultation process",
            "Professional interior designer appointment",
            "Book appointment with designer",
        ],
        "conversational": [
            "I need help designing my living room",
            "Modular wardrobe design ideas",
            "Home transformation ideas",
            "Bathroom renovation ideas",
            "Kitchen design inspiration",
            "Interior design tips for small spaces",
        ],
        "general": [
            "Asian Paints interior design",
            "Modular kitchen designs",
            "Beautiful Homes services",
            "Weatherseal doors and windows",
            "Curtains and blinds selection",
            "Bathware products",
        ],
    }

    for query_type, queries in example_queries.items():
        print(f"\n🔍 {query_type.upper()} QUERIES:")
        print("-" * 50)
        for query in queries:
            print(f"  • {query}")

    print("\n" + "=" * 70)
    print("💡 EXPECTED RESPONSE PATTERNS")
    print("=" * 70)

    print("\n💰 BUDGET RESPONSES:")
    print("- Detailed cost breakdown and estimates")
    print("- Budget calculator recommendations")
    print("- Price ranges for different packages")
    print("- Cost optimization tips")
    print("- Payment options and financing")

    print("\n📅 CONSULTATION RESPONSES:")
    print("- Step-by-step booking process")
    print("- Store locations and contact information")
    print("- What to prepare for consultation")
    print("- 3D visualization benefits")
    print("- Professional designer expertise")

    print("\n💬 CONVERSATIONAL RESPONSES:")
    print("- Warm and welcoming tone")
    print("- Design inspiration and ideas")
    print("- Personalized recommendations")
    print("- Beautiful Homes advantages")
    print("- Next steps and guidance")

    print("\n🏠 GENERAL RESPONSES:")
    print("- Structured service recommendations")
    print("- Asian Paints brand trust")
    print("- Quality and warranty information")
    print("- 60+ stores network")
    print("- Professional installation services")


def test_prompt_templates():
    """Test the Beautiful Homes prompt templates directly"""

    print("\n" + "=" * 70)
    print("📋 BEAUTIFUL HOMES PROMPT TEMPLATE EXAMPLES")
    print("=" * 70)

    from custom_prompts import (
        interior_design_prompt,
        conversational_interior_prompt,
        budget_planning_prompt,
        design_consultation_prompt,
    )

    # Test with sample queries
    test_queries = {
        "interior_design": "I need a modular kitchen design",
        "conversational": "Help me design my living room",
        "budget": "What's the cost of home interiors?",
        "consultation": "How do I book a consultation?",
    }

    for prompt_name, query in test_queries.items():
        print(f"\n🔍 Testing {prompt_name.upper()} prompt with query: '{query}'")
        print("-" * 60)

        if prompt_name == "interior_design":
            formatted_prompt = interior_design_prompt.format(query_str=query)
        elif prompt_name == "conversational":
            formatted_prompt = conversational_interior_prompt.format(query_str=query)
        elif prompt_name == "budget":
            formatted_prompt = budget_planning_prompt.format(query_str=query)
        elif prompt_name == "consultation":
            formatted_prompt = design_consultation_prompt.format(query_str=query)

        print(
            formatted_prompt[:600] + "..."
            if len(formatted_prompt) > 600
            else formatted_prompt
        )


def test_beautiful_homes_services():
    """Test Beautiful Homes specific services and features"""

    print("\n" + "=" * 70)
    print("🏠 BEAUTIFUL HOMES SERVICES & FEATURES")
    print("=" * 70)

    services = {
        "Modular Kitchens": {
            "features": [
                "Custom designs",
                "3D visualization",
                "Professional installation",
            ],
            "warranty": "Up to 25 years",
            "stores": "60+ locations",
        },
        "Modular Wardrobes": {
            "features": [
                "Personalized storage",
                "Space optimization",
                "Quality materials",
            ],
            "warranty": "Up to 25 years",
            "stores": "60+ locations",
        },
        "Doors & Windows": {
            "features": [
                "Weatherseal technology",
                "Energy efficient",
                "Durable materials",
            ],
            "brand": "Weatherseal by Asian Paints",
            "stores": "60+ locations",
        },
        "Curtains & Blinds": {
            "features": [
                "Complete window treatment",
                "Style variety",
                "Professional installation",
            ],
            "warranty": "Quality assured",
            "stores": "60+ locations",
        },
        "Bathware": {
            "features": [
                "Innovative designs",
                "Durable materials",
                "Modern aesthetics",
            ],
            "warranty": "Quality assured",
            "stores": "60+ locations",
        },
        "Lighting": {
            "features": ["Trendy designs", "Functional solutions", "Energy efficient"],
            "warranty": "Quality assured",
            "stores": "60+ locations",
        },
        "Furniture": {
            "features": [
                "Handcrafted collection",
                "Curated designs",
                "Quality materials",
            ],
            "warranty": "Quality assured",
            "stores": "60+ locations",
        },
    }

    for service, details in services.items():
        print(f"\n🎨 {service}:")
        print(f"  Features: {', '.join(details['features'])}")
        if "warranty" in details:
            print(f"  Warranty: {details['warranty']}")
        if "brand" in details:
            print(f"  Brand: {details['brand']}")
        print(f"  Availability: {details['stores']}")


if __name__ == "__main__":
    test_beautiful_homes_prompts()
    test_prompt_templates()
    test_beautiful_homes_services()

    print("\n" + "=" * 70)
    print("✅ BEAUTIFUL HOMES TESTING COMPLETE")
    print("=" * 70)
    print("\nTo test with actual data:")
    print("1. Ensure you have Beautiful Homes data in data_sources/ directory")
    print("2. Run: python build_index.py")
    print("3. Start the server: python main.py")
    print("4. Test different query types in the frontend")
    print("\n🏠 Beautiful Homes by Asian Paints - Transforming Homes with Love! 🏠")
