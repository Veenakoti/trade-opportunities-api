def fetch_market_data(sector: str):
    sample_data = {
        "technology": [
            "IT exports from India continue to grow",
            "AI startups receiving strong investments",
            "Government digital initiatives expanding"
        ],
        "pharmaceuticals": [
            "India pharma exports increasing globally",
            "Generic medicine demand rising",
            "Government healthcare manufacturing support"
        ],
        "agriculture": [
            "Agritech adoption growing rapidly",
            "Export demand for grains increasing",
            "Government subsidy programs active"
        ]
    }

    return sample_data.get(
        sector.lower(),
        [
            f"{sector} sector demand increasing in India",
            f"Government support available for {sector}",
            f"Trade opportunities emerging in {sector}"
        ]
    )