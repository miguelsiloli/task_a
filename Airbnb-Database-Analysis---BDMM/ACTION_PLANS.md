# ACTION PLANS FOR PART A TASKS
**Author:** Miguel Oliveira (20250379)
**Date:** April 3, 2026
**Based on:** Comprehensive EDA Analysis (EDA_Analysis.ipynb)

---

## TABLE OF CONTENTS
1. [Task A1: Price Analysis - Action Plan](#task-a1-price-analysis)
2. [Task A2: Query Pipeline Analysis - Action Plan](#task-a2-query-pipeline-analysis)
3. [Task A3: Analytical Price Suggestion - Action Plan](#task-a3-analytical-price-suggestion)

---

# TASK A1: PRICE ANALYSIS

## Objective
Analyze prices of properties in Hong Kong, Montreal, and Barcelona for 3 people staying 1 week. Create box plots for 5 property types (Apartment, Guesthouse, Hostel, House, Townhouse) showing price per person per night.

## EDA Findings Relevant to A1

### Data Availability by City & Property Type

| City | Total | Apartment | House | Guesthouse | Hostel | Townhouse |
|------|-------|-----------|-------|------------|--------|-----------|
| Hong Kong | 619 | 444 | 26 | 12 | 12 | 1 |
| Montreal | 648 | 466 | 44 | 2 | 2 | 17 |
| Barcelona | 632 | 534 | 8 | 2 | 3 | 1 |

**⚠️ Critical Issues Identified:**
- Very small samples for some property types (e.g., only 1 Townhouse in Hong Kong & Barcelona)
- Montreal & Barcelona have only 2 Guesthouses each
- Barcelona has only 3 Hostels

### Price Distribution Insights
- Average price across all properties: $278.77
- Price range: $9.00 - $48,842.00 (extreme outlier present)
- Prices are right-skewed (typical for real estate)
- ~72% of properties have cleaning fees (avg ~$40-60)
- 100% have extra_people field (many are $0)

## ASSUMPTIONS & DECISIONS

### 1. Handling Small Sample Sizes
**Decision:** Include all property types despite small samples, but clearly document limitations.

**Justification:**
- Task explicitly requires all 5 property types
- Small samples will result in less reliable statistical measures
- Box plots will still show the data range, but median/IQR may not be representative
- **Action:** Add footnote in deliverable explaining sample size limitations

### 2. Price Calculation Formula
**Decision:** Use the following formula for price per person per night:

```
Total Cost for 1 week (7 nights, 3 people) =
    (nightly_price × 7) +
    cleaning_fee +
    (extra_people_fee × extra_guests × 7)

where:
    extra_guests = max(0, 3 - guests_included)

Price Per Person Per Night = Total Cost / (3 persons × 7 nights)
```

**Justification:**
- Task specifies: "3 people, 1 week, including cleaning fee etc."
- Many properties have guests_included < 3, so extra_people fee applies
- Cleaning fee is one-time charge for the stay
- This reflects actual cost a group of 3 would pay

### 3. Handling Missing Cleaning Fees
**Decision:** Treat missing/null cleaning_fee as $0.00

**Justification:**
- EDA shows ~28% of properties lack cleaning_fee
- Most reasonable interpretation: hosts include cleaning in nightly rate
- Alternative would be to exclude these properties, reducing sample size
- Industry practice: some hosts don't charge separate cleaning fees

### 4. Handling Price Outliers
**Decision:** KEEP all data points including outliers, but ensure box plots properly display them.

**Justification:**
- Task does not specify removing outliers
- Box plots by design show outliers as individual points
- Max price of $48,842 likely valid (luxury villa) or data entry error
- Removing outliers without justification could bias results
- **Mitigation:** Use logarithmic scale if visualization is unclear; mention outliers in analysis

### 5. Property Type Matching
**Decision:** Use exact string matching for property_type field.

**Justification:**
- EDA shows property_type values are clean and standardized
- No variations like "Apartments" vs "Apartment" found
- All 5 required types exist in database

### 6. Handling Properties with 0 Beds/Bedrooms
**Decision:** Include these properties if they meet other criteria.

**Justification:**
- Some property types (like Hostels) may legitimately have shared/flexible sleeping arrangements
- Filtering them out could create bias
- Not relevant to price calculation which is independent of beds

## IMPLEMENTATION STEPS

### Step 1: Data Extraction & Preparation
```python
# MongoDB aggregation pipeline
pipeline = [
    # Filter for relevant cities
    {'$match': {
        'address.market': {'$in': ['Hong Kong', 'Montreal', 'Barcelona']},
        'property_type': {'$in': ['Apartment', 'House', 'Guesthouse', 'Hostel', 'Townhouse']}
    }},

    # Project needed fields and calculate total cost
    {'$project': {
        'city': '$address.market',
        'property_type': 1,
        'price': {'$toDouble': '$price'},
        'cleaning_fee': {'$ifNull': [{'$toDouble': '$cleaning_fee'}, 0]},
        'extra_people': {'$toDouble': '$extra_people'},
        'guests_included': 1
    }},

    # Add calculated fields
    {'$addFields': {
        'extra_guests': {'$max': [0, {'$subtract': [3, '$guests_included']}]},
        'total_cost': {
            '$add': [
                {'$multiply': ['$price', 7]},  # 7 nights
                '$cleaning_fee',  # one-time fee
                {'$multiply': ['$extra_people', {'$max': [0, {'$subtract': [3, '$guests_included']}]}, 7]}
            ]
        }
    }},

    # Calculate price per person per night
    {'$addFields': {
        'price_per_person_per_night': {'$divide': ['$total_cost', 21]}  # 3 people × 7 nights
    }}
]
```

### Step 2: Create Box Plots
- **Layout:** 5 rows (one per property type) × 3 columns (one per city) = 15 box plots
- **Orientation:** Property types on rows for easy comparison across cities
- **Visual elements:**
  - Box: IQR (25th to 75th percentile)
  - Line inside box: Median
  - Whiskers: Min and Max (within 1.5×IQR)
  - Points: Outliers beyond whiskers
- **Styling:**
  - Different color per city for easy identification
  - Clear labels and title
  - Y-axis: Price per person per night ($)
  - X-axis: Cities

### Step 3: Statistical Summary Table
Create supplementary table showing for each combination:
- Count (N)
- Min, Q1, Median, Q3, Max
- Mean (for reference)
- Standard deviation

### Step 4: Analysis & Interpretation (250-350 words)
Address the following points:
1. **Price variations across cities:**
   - Which city is most/least expensive overall?
   - Are there consistent patterns across property types?

2. **Price variations across property types:**
   - Which property types are most/least expensive?
   - How does this vary by city?

3. **Data reliability concerns:**
   - Mention small sample sizes for specific combinations
   - Impact on median/IQR reliability

4. **Outlier analysis:**
   - Identify significant outliers
   - Possible explanations (luxury properties, data errors)

5. **Practical insights:**
   - Best value for 3 people staying 1 week
   - Price ranges to expect in each city/type combination

6. **Limitations:**
   - Small samples for Guesthouse, Hostel, Townhouse
   - Potential seasonal variations not captured
   - Currency/exchange rate considerations if applicable

## DELIVERABLES CHECKLIST
- [ ] Assumptions and decisions document (this section)
- [ ] One graph with 15 box plots (property types on rows, cities on columns)
- [ ] Result analysis and interpretation (250-350 words)
- [ ] Statistical summary table (supplementary, optional)

## RISKS & MITIGATIONS

| Risk | Impact | Mitigation |
|------|--------|------------|
| Small sample sizes | Unreliable statistics | Document in assumptions; show actual counts on plots |
| Extreme outliers | Skewed visualization | Use appropriate scale; mention in analysis |
| Missing cleaning fees | Underestimated costs | Conservative assumption ($0 = included in price) |
| Currency differences | Inconsistent pricing | Verify all prices in same currency; mention if mixed |

---

# TASK A2: QUERY PIPELINE ANALYSIS

## Objective
Calculate accommodation prices in New York for properties with ALL required amenities (Wifi, Hair dryer, 24-hour check-in, Air conditioning, Bed linens), categorized as wheelchair-friendly or family-friendly. Optimize query performance using indexes and pipeline stages.

## EDA Findings Relevant to A2

### New York Property Distribution
- Total properties: 607
- Property types: Diverse, with Apartment being dominant

### Amenity Coverage in New York
| Amenity | Properties | Coverage |
|---------|-----------|----------|
| Wifi | 599 | 98.7% |
| Air conditioning | 538 | 88.6% |
| Hair dryer | 400 | 65.9% |
| Bed linens | 183 | 30.1% |
| **24-hour check-in** | **114** | **18.8%** |

**🚨 CRITICAL ISSUE:** Only ~19% of properties have "24-hour check-in" amenity!

### Estimated Sample Size
Properties with ALL required amenities: **~50-100 (estimated)**

This is a significant constraint that will:
- Limit the analysis to a small subset
- Reduce statistical power
- May not yield 5 property types with sufficient samples

## ASSUMPTIONS & DECISIONS

### 1. Amenity Matching Strategy
**Decision:** Use exact string matching with case-sensitive search, but FIRST verify exact amenity names in database.

**Justification:**
- EDA suggests amenity names may have variations
- Need to check for: "24-hour check-in" vs "24 hour check-in" vs "Self check-in"
- **Action:** Run exploratory query to find all amenities containing "check", "24", "hour"

**Contingency Plan:**
If "24-hour check-in" has very low coverage:
- **Option 1:** Check if similar amenities exist (e.g., "Self check-in", "Keypad")
- **Option 2:** Document limitation and proceed with available data
- **Option 3:** Consult with instructor if requirements can be clarified

### 2. Price Calculation Formula
**Decision:** Same as Task A1:

```
Total Cost for 1 week (7 nights, 3 people) =
    (nightly_price × 7) +
    cleaning_fee +
    (extra_people_fee × extra_guests × 7)

Price Per Person Per Night = Total Cost / 21
```

**Justification:** Consistent with Task A1 methodology

### 3. Wheelchair-Friendly vs Family-Friendly Classification
**Decision:** A property can belong to BOTH categories if it has amenities from both groups.

**Justification:**
- Task says "distinguish between two categories" but doesn't say "mutually exclusive"
- Real-world properties can be both accessible and family-friendly
- Will create two separate analyses: one for wheelchair, one for family
- Some properties may appear in both analyses

### 4. Handling "At Least One" Requirement
**Decision:** Use MongoDB `$or` operator within amenities array.

```python
wheelchair_filter = {
    'amenities': {
        '$in': ['Elevator', 'Ground floor access', 'Wheelchair accessible',
                'Wide doorway', 'Disabled parking spot']
    }
}
```

**Justification:**
- `$in` on array field checks if array contains at least one of the values
- Efficient query pattern in MongoDB
- Clear and maintainable code

### 5. "Five Most Numerous Property Types"
**Decision:** Determine the top 5 property types AFTER filtering for required amenities.

**Justification:**
- Task says "five most numerous property types" in context of filtered properties
- Computing on full New York dataset could include types with 0 properties after filtering
- More meaningful to show types that actually exist in filtered set

### 6. Query Optimization Strategy
**Decision:** Implement the following optimizations in sequence:

**Stage 1 - Baseline (No optimization):**
- Run aggregation pipeline without indexes
- Measure performance with `.explain("executionStats")`

**Stage 2 - Index on Market:**
```javascript
db.listingsAndReviews_HW2.createIndex({"address.market": 1})
```

**Stage 3 - Compound Index on Market + Amenities:**
```javascript
db.listingsAndReviews_HW2.createIndex({
    "address.market": 1,
    "amenities": 1
})
```

**Stage 4 - Pipeline Stage Optimization:**
- Move `$match` stages as early as possible
- Use `$project` to reduce document size early
- Minimize data passed between stages

**Justification:**
- Incremental approach allows measuring impact of each optimization
- Market filter is highly selective (607/5555 = 11%)
- Amenities array filtering benefits from multikey index
- Early filtering reduces data volume in pipeline

### 7. Comparison Metrics
**Decision:** Track the following metrics for before/after comparison:

| Metric | Description | Why It Matters |
|--------|-------------|----------------|
| Execution Time (ms) | Total query execution time | Overall performance |
| Documents Examined | Number of docs scanned | Index effectiveness |
| Documents Returned | Number of results | Output verification |
| Keys Examined | Number of index keys scanned | Index efficiency |
| Index Used | Which index (if any) | Optimization validation |
| Total Keys Examined / Total Docs Examined | Ratio | Index selectivity |
| Memory Usage (bytes) | Pipeline memory consumption | Resource efficiency |

**Justification:**
- Comprehensive view of query performance
- Industry-standard MongoDB metrics
- Allows identifying specific bottlenecks

### 8. Handling Missing Fees (Same as A1)
**Decision:** Missing cleaning_fee = $0

**Justification:** Consistency across tasks

## IMPLEMENTATION STEPS

### Step 1: Verify Amenity Names
```python
# Exploratory query to check amenity variations
pipeline = [
    {'$match': {'address.market': 'New York'}},
    {'$unwind': '$amenities'},
    {'$group': {'_id': '$amenities', 'count': {'$sum': 1}}},
    {'$match': {
        '$or': [
            {'_id': {'$regex': 'check', '$options': 'i'}},
            {'_id': {'$regex': '24', '$options': 'i'}},
            {'_id': {'$regex': 'wifi', '$options': 'i'}},
            # ... other search terms
        ]
    }},
    {'$sort': {'count': -1}}
]
```

**Action:** Adjust required amenity list based on findings.

### Step 2: Baseline Query (No Optimization)
```python
baseline_pipeline = [
    # Filter for New York
    {'$match': {'address.market': 'New York'}},

    # Filter for ALL required amenities
    {'$match': {
        'amenities': {
            '$all': [
                'Wifi', 'Hair dryer', '24-hour check-in',  # ⚠️ Verify exact names
                'Air conditioning', 'Bed linens'
            ]
        }
    }},

    # Calculate price per person per night
    {'$addFields': {
        'cleaning_fee_val': {'$ifNull': [{'$toDouble': '$cleaning_fee'}, 0]},
        'extra_people_val': {'$toDouble': '$extra_people'},
        'extra_guests': {'$max': [0, {'$subtract': [3, '$guests_included']}]}
    }},
    {'$addFields': {
        'total_cost': {
            '$add': [
                {'$multiply': [{'$toDouble': '$price'}, 7]},
                '$cleaning_fee_val',
                {'$multiply': ['$extra_people_val', '$extra_guests', 7]}
            ]
        }
    }},
    {'$addFields': {
        'price_per_person_per_night': {'$divide': ['$total_cost', 21]}
    }},

    # Categorize as wheelchair or family friendly
    {'$addFields': {
        'is_wheelchair_friendly': {
            '$gt': [
                {'$size': {
                    '$setIntersection': [
                        '$amenities',
                        ['Elevator', 'Ground floor access', 'Wheelchair accessible',
                         'Wide doorway', 'Disabled parking spot']
                    ]
                }},
                0
            ]
        },
        'is_family_friendly': {
            '$gt': [
                {'$size': {
                    '$setIntersection': [
                        '$amenities',
                        ['Crib', 'Family/kid friendly', 'Stair gates', 'Table corner guards']
                    ]
                }},
                0
            ]
        }
    }},

    # Keep relevant fields
    {'$project': {
        'property_type': 1,
        'price_per_person_per_night': 1,
        'is_wheelchair_friendly': 1,
        'is_family_friendly': 1
    }}
]

# Execute with explain
result = collection.aggregate(baseline_pipeline).explain("executionStats")
```

### Step 3: Create Indexes
```python
# Index 1: Simple market index
collection.create_index([("address.market", 1)])

# Index 2: Compound index (market + amenities)
collection.create_index([
    ("address.market", 1),
    ("amenities", 1)
])

# Note: amenities is an array, so this creates a multikey index
```

### Step 4: Optimized Query
```python
optimized_pipeline = [
    # ✅ OPTIMIZATION 1: Compound filter in single $match stage
    {'$match': {
        'address.market': 'New York',
        'amenities': {
            '$all': ['Wifi', 'Hair dryer', '24-hour check-in',
                     'Air conditioning', 'Bed linens']
        }
    }},

    # ✅ OPTIMIZATION 2: Early projection to reduce document size
    {'$project': {
        'property_type': 1,
        'price': {'$toDouble': '$price'},
        'cleaning_fee': {'$ifNull': [{'$toDouble': '$cleaning_fee'}, 0]},
        'extra_people': {'$toDouble': '$extra_people'},
        'guests_included': 1,
        'amenities': 1
    }},

    # Calculate derived fields
    {'$addFields': {
        'extra_guests': {'$max': [0, {'$subtract': [3, '$guests_included']}]},
    }},
    {'$addFields': {
        'total_cost': {
            '$add': [
                {'$multiply': ['$price', 7]},
                '$cleaning_fee',
                {'$multiply': ['$extra_people', '$extra_guests', 7]}
            ]
        }
    }},
    {'$addFields': {
        'price_per_person_per_night': {'$divide': ['$total_cost', 21]},
        'is_wheelchair_friendly': {
            '$gt': [
                {'$size': {
                    '$setIntersection': [
                        '$amenities',
                        ['Elevator', 'Ground floor access', 'Wheelchair accessible',
                         'Wide doorway', 'Disabled parking spot']
                    ]
                }},
                0
            ]
        },
        'is_family_friendly': {
            '$gt': [
                {'$size': {
                    '$setIntersection': [
                        '$amenities',
                        ['Crib', 'Family/kid friendly', 'Stair gates', 'Table corner guards']
                    ]
                }},
                0
            ]
        }
    }},

    # ✅ OPTIMIZATION 3: Final projection to minimize output size
    {'$project': {
        'property_type': 1,
        'price_per_person_per_night': 1,
        'is_wheelchair_friendly': 1,
        'is_family_friendly': 1
    }}
]
```

### Step 5: Find Top 5 Property Types per Category
```python
# For wheelchair-friendly
top5_wheelchair = collection.aggregate([
    # ... optimized pipeline ...
    {'$match': {'is_wheelchair_friendly': True}},
    {'$group': {'_id': '$property_type', 'count': {'$sum': 1}}},
    {'$sort': {'count': -1}},
    {'$limit': 5}
])

# For family-friendly
top5_family = collection.aggregate([
    # ... optimized pipeline ...
    {'$match': {'is_family_friendly': True}},
    {'$group': {'_id': '$property_type', 'count': {'$sum': 1}}},
    {'$sort': {'count': -1}},
    {'$limit': 5}
])
```

### Step 6: Create Visualizations
**Layout:** 2 categories × 5 property types = 10 box plots
- Arrange side-by-side for comparison
- X-axis: Property type (top 5 per category)
- Y-axis: Price per person per night
- Color code by category (wheelchair vs family)

### Step 7: Performance Comparison Table
Create table comparing baseline vs optimized:

| Metric | Baseline | Optimized | Improvement |
|--------|----------|-----------|-------------|
| Execution Time (ms) | X | Y | Z% |
| Docs Examined | A | B | C% |
| Keys Examined | D | E | F% |
| Index Used | None | address.market_1_amenities_1 | ✅ |
| Memory (bytes) | G | H | I% |

### Step 8: Analysis & Interpretation (max 200 words)
Address:
1. Price differences between wheelchair and family-friendly properties
2. Which property types are most common in each category
3. Impact of amenity requirements on sample size
4. Performance improvement from optimizations
5. Which optimization had the biggest impact

## DELIVERABLES CHECKLIST
- [ ] Assumptions and decisions (including amenity name verification)
- [ ] Visual with 10 box plots (5 types × 2 categories, side-by-side)
- [ ] Table with query performance comparison (before/after optimization)
- [ ] Result analysis and interpretation (max 200 words)

## RISKS & MITIGATIONS

| Risk | Impact | Mitigation |
|------|--------|------------|
| Very small sample after filtering | Unreliable analysis | Document limitation; verify amenity names |
| Amenity name mismatches | 0 results | Exploratory query to verify exact names |
| Less than 5 property types | Can't create 10 box plots | Use all available types; document |
| Index doesn't improve performance | Failed optimization | Try alternative index strategies; analyze explain output |

---

# TASK A3: ANALYTICAL PRICE SUGGESTION

## Objective
Suggest prices for properties missing prices by analyzing similar properties based on property type, location, amenities, reviews, and other features. Use sentiment analysis on reviews if needed.

## EDA Findings Relevant to A3

### 🚨 CRITICAL ISSUE
**Current database status:** ALL 5,555 properties have prices (0 properties without prices)

**Task requirement:** "A number of properties in the collection are missing prices"

**This is a blocking issue for Task A3.**

## ASSUMPTIONS & DECISIONS

### 1. Addressing the Missing Prices Issue
**Decision:** Three possible approaches (choose based on instructor guidance):

**Option A: Create Synthetic Missing Prices (Recommended)**
- Randomly select ~5-10% of properties (250-500 properties)
- Set their price field to `null`
- Use remaining properties as reference for suggestions
- Document this clearly in assumptions

**Justification:**
- Simulates realistic scenario
- Allows completing the task as intended
- Provides good sample size for testing methodology
- Enables validation (compare suggested vs actual removed prices)

**Option B: Reinterpret Task**
- Focus on properties with unusually low/high prices as "outliers needing review"
- Suggest alternative prices based on similar properties
- Frame as "price optimization" rather than "price suggestion for missing"

**Option C: Wait for Database Update**
- Check if database file needs to be updated
- Consult with instructor

**Chosen Approach:** Will document all three options and recommend Option A for demonstration purposes.

### 2. Similarity Criteria for Price Suggestion
**Decision:** Use multi-factor similarity scoring based on:

**Primary Factors (Mandatory Match):**
1. **Location (address.market):** Must be same city
2. **Property Type:** Must be same type (Apartment, House, etc.)

**Secondary Factors (Weighted Scoring):**
3. **Accommodates:** Properties with similar capacity (±2 people)
4. **Bedrooms:** Similar size (±1 bedroom)
5. **Bathrooms:** Similar amenities (±0.5 bathroom)
6. **Number of amenities:** Similar amenity count (±5 amenities)

**Tertiary Factors (Optional Enhancement):**
7. **Specific high-value amenities:** Pool, Hot tub, Gym, etc.
8. **Review sentiment:** Positive vs negative sentiment
9. **Host characteristics:** Superhost status, professional vs amateur

**Justification:**
- Location & property type are most important for pricing
- Size-related factors (accommodates, bedrooms) directly correlate with price
- Amenity count is proxy for property quality/features
- Review sentiment provides quality signal
- Hierarchical approach allows finding matches even if perfect match unavailable

### 3. Price Suggestion Algorithm
**Decision:** Use **Weighted K-Nearest Neighbors (K-NN)** approach:

```python
def suggest_price(property_without_price):
    # Step 1: Find candidates (same city & property type)
    candidates = find_properties(
        market=property.market,
        property_type=property.property_type,
        price_exists=True
    )

    # Step 2: Calculate similarity scores
    for candidate in candidates:
        score = calculate_similarity(property, candidate)

    # Step 3: Select top K most similar (K=10)
    similar_properties = top_k(candidates, k=10)

    # Step 4: Calculate weighted average price
    suggested_price = weighted_average(similar_properties)

    return suggested_price
```

**Similarity Scoring Formula:**
```python
similarity_score = (
    0.30 × accommodates_similarity +
    0.25 × bedrooms_similarity +
    0.15 × bathrooms_similarity +
    0.15 × amenities_similarity +
    0.10 × review_sentiment_similarity +
    0.05 × host_quality_similarity
)

where each component is normalized to [0, 1] range
```

**Justification:**
- K-NN is standard approach for this type of problem
- Weighted average more robust than simple average
- K=10 provides good balance (enough data, not too diluted)
- Weights reflect importance of factors based on real estate pricing literature
- Accommodates & bedrooms weighted highest (direct price drivers)

### 4. Sentiment Analysis Approach
**Decision:** Use **TextBlob** for sentiment analysis on review comments.

```python
from textblob import TextBlob

def analyze_review_sentiment(reviews):
    sentiments = []
    for review in reviews:
        blob = TextBlob(review['comments'])
        sentiments.append(blob.sentiment.polarity)  # -1 to +1

    avg_sentiment = mean(sentiments) if sentiments else 0
    return avg_sentiment
```

**Justification:**
- TextBlob is simple, fast, and available in Python
- Polarity score (-1 to +1) is easy to normalize
- Sentiment can indicate property quality beyond numerical ratings
- EDA shows all properties have reviews (except new listings)
- Alternative (ChatGPT API) would be slower and cost money

### 5. Handling Properties with No Similar Matches
**Decision:** Use fallback strategy:

1. If < 3 similar properties found with primary factors: Relax property_type to broader category
2. If still insufficient: Use city median for that property type
3. Document which properties used fallback

**Justification:**
- Ensures all properties get a suggestion
- City/type median is reasonable baseline
- Transparency important for evaluation

### 6. Validation Strategy
**Decision:** If using synthetic missing prices (Option A), validate suggestions:

```python
# Calculate error metrics
MAE = mean(|suggested_price - actual_price|)
MAPE = mean(|suggested_price - actual_price| / actual_price) × 100%
```

**Justification:**
- Quantitative assessment of suggestion quality
- Industry-standard metrics for price prediction
- Helps refine similarity weights if needed

### 7. Box Plot Creation (Same as A1)
**Decision:** Create 15 box plots for suggested prices:
- 5 property types × 3 cities (Hong Kong, Montreal, Barcelona)
- Show distribution of SUGGESTED prices only
- Group by property type (not city) as per task requirement

**Justification:**
- Consistent visualization with Task A1
- Allows comparing suggested price distributions across cities
- Validates that suggestions are realistic (similar to actual market rates)

## IMPLEMENTATION STEPS

### Step 1: Create Synthetic Missing Prices (if using Option A)
```python
import random

# Get all property IDs
all_properties = list(collection.find({}, {'_id': 1}))

# Randomly select 5% (277 properties)
sample_size = int(len(all_properties) * 0.05)
properties_to_null = random.sample(all_properties, sample_size)

# Store original prices for validation
original_prices = {}
for prop in properties_to_null:
    doc = collection.find_one({'_id': prop['_id']}, {'price': 1})
    original_prices[prop['_id']] = doc['price']

    # Set price to null
    collection.update_one(
        {'_id': prop['_id']},
        {'$set': {'price': None}}
    )

# Save original prices for validation
with open('validation_prices.json', 'w') as f:
    json.dump(original_prices, f)
```

### Step 2: Implement Similarity Calculation
```python
def calculate_similarity(prop_a, prop_b):
    """Calculate similarity score between two properties."""

    # Accommodates similarity (normalized difference)
    acc_diff = abs(prop_a['accommodates'] - prop_b['accommodates'])
    acc_sim = max(0, 1 - acc_diff / 10)  # max difference = 10

    # Bedrooms similarity
    bed_diff = abs(prop_a['bedrooms'] - prop_b['bedrooms'])
    bed_sim = max(0, 1 - bed_diff / 5)  # max difference = 5

    # Bathrooms similarity
    bath_diff = abs(prop_a['bathrooms'] - prop_b['bathrooms'])
    bath_sim = max(0, 1 - bath_diff / 3)  # max difference = 3

    # Amenities similarity (Jaccard index)
    amenities_a = set(prop_a.get('amenities', []))
    amenities_b = set(prop_b.get('amenities', []))

    if len(amenities_a) == 0 and len(amenities_b) == 0:
        amen_sim = 1.0
    else:
        intersection = len(amenities_a & amenities_b)
        union = len(amenities_a | amenities_b)
        amen_sim = intersection / union if union > 0 else 0

    # Review sentiment similarity (if available)
    if 'review_sentiment' in prop_a and 'review_sentiment' in prop_b:
        sent_diff = abs(prop_a['review_sentiment'] - prop_b['review_sentiment'])
        sent_sim = 1 - (sent_diff / 2)  # sentiment range is -1 to +1
    else:
        sent_sim = 0.5  # neutral if not available

    # Host quality similarity (superhost, response rate)
    host_sim = 0.5  # default
    if 'host' in prop_a and 'host' in prop_b:
        if prop_a['host'].get('host_is_superhost') == prop_b['host'].get('host_is_superhost'):
            host_sim = 1.0
        else:
            host_sim = 0.0

    # Weighted combination
    total_similarity = (
        0.30 * acc_sim +
        0.25 * bed_sim +
        0.15 * bath_sim +
        0.15 * amen_sim +
        0.10 * sent_sim +
        0.05 * host_sim
    )

    return total_similarity
```

### Step 3: Analyze Review Sentiment
```python
from textblob import TextBlob
from statistics import mean

def analyze_property_sentiment(property_id):
    """Analyze sentiment of all reviews for a property."""

    reviews = collection.find_one(
        {'_id': property_id},
        {'reviews': 1}
    ).get('reviews', [])

    if not reviews:
        return 0.0  # neutral if no reviews

    sentiments = []
    for review in reviews:
        if 'comments' in review and review['comments']:
            blob = TextBlob(review['comments'])
            sentiments.append(blob.sentiment.polarity)

    return mean(sentiments) if sentiments else 0.0

# Add sentiment scores to all properties
for doc in collection.find():
    sentiment = analyze_property_sentiment(doc['_id'])
    collection.update_one(
        {'_id': doc['_id']},
        {'$set': {'review_sentiment': sentiment}}
    )
```

### Step 4: Implement Price Suggestion Function
```python
def suggest_price_for_property(property_id, k=10):
    """Suggest price for a property without a price."""

    # Get property details
    target_property = collection.find_one({'_id': property_id})

    if target_property.get('price') is not None:
        return None  # Already has a price

    # Find candidate properties (same city & type, with prices)
    candidates = list(collection.find({
        'address.market': target_property['address']['market'],
        'property_type': target_property['property_type'],
        'price': {'$ne': None}
    }))

    if len(candidates) < 3:
        # Fallback: Use city median for property type
        fallback_price = calculate_city_type_median(
            target_property['address']['market'],
            target_property['property_type']
        )
        return {
            'suggested_price': fallback_price,
            'method': 'fallback_median',
            'similar_properties': []
        }

    # Calculate similarity scores
    similarities = []
    for candidate in candidates:
        score = calculate_similarity(target_property, candidate)
        similarities.append({
            'property_id': candidate['_id'],
            'score': score,
            'price': float(str(candidate['price']))
        })

    # Sort by similarity and take top K
    similarities.sort(key=lambda x: x['score'], reverse=True)
    top_k_similar = similarities[:k]

    # Calculate weighted average price
    total_weight = sum(s['score'] for s in top_k_similar)
    weighted_price = sum(s['score'] * s['price'] for s in top_k_similar) / total_weight

    return {
        'suggested_price': round(weighted_price, 2),
        'method': 'weighted_knn',
        'similar_properties': top_k_similar,
        'avg_similarity_score': mean([s['score'] for s in top_k_similar])
    }
```

### Step 5: Generate Suggestions for All Properties Without Prices
```python
# Find all properties without prices
properties_missing_price = list(collection.find({'price': None}))

print(f"Found {len(properties_missing_price)} properties without prices")

# Generate suggestions
suggestions = []
for prop in properties_missing_price:
    result = suggest_price_for_property(prop['_id'], k=10)
    if result:
        # Update database with suggestion
        collection.update_one(
            {'_id': prop['_id']},
            {'$set': {
                'price_suggestion': result['suggested_price'],
                'suggestion_method': result['method'],
                'suggestion_confidence': result.get('avg_similarity_score', 0),
                'similar_properties_used': [s['property_id'] for s in result.get('similar_properties', [])]
            }}
        )
        suggestions.append({
            '_id': prop['_id'],
            'market': prop['address']['market'],
            'property_type': prop['property_type'],
            'suggested_price': result['suggested_price'],
            'method': result['method']
        })

# Save suggestions to file
df_suggestions = pd.DataFrame(suggestions)
df_suggestions.to_csv('price_suggestions.csv', index=False)
```

### Step 6: Validate Suggestions (if using synthetic missing prices)
```python
# Load original prices
with open('validation_prices.json', 'r') as f:
    original_prices = json.load(f)

# Compare suggested vs actual
errors = []
for prop_id, actual_price in original_prices.items():
    doc = collection.find_one({'_id': prop_id})
    suggested = doc.get('price_suggestion')

    if suggested:
        actual_val = float(str(actual_price))
        error = abs(suggested - actual_val)
        pct_error = (error / actual_val) * 100

        errors.append({
            'property_id': prop_id,
            'actual': actual_val,
            'suggested': suggested,
            'abs_error': error,
            'pct_error': pct_error
        })

df_errors = pd.DataFrame(errors)
print(f"MAE: ${df_errors['abs_error'].mean():.2f}")
print(f"MAPE: {df_errors['pct_error'].mean():.2f}%")
print(f"Median Error: ${df_errors['abs_error'].median():.2f}")
```

### Step 7: Create Box Plots for Suggested Prices
Filter to Hong Kong, Montreal, Barcelona and create 15 box plots showing suggested price distributions by property type.

```python
# Get suggested prices for relevant cities
suggested_data = list(collection.find({
    'address.market': {'$in': ['Hong Kong', 'Montreal', 'Barcelona']},
    'property_type': {'$in': ['Apartment', 'House', 'Guesthouse', 'Hostel', 'Townhouse']},
    'price_suggestion': {'$ne': None}
}))

# Convert to DataFrame
df_plot = pd.DataFrame([{
    'city': d['address']['market'],
    'property_type': d['property_type'],
    'suggested_price_per_person_night': calculate_price_per_person_night(d['price_suggestion'])
} for d in suggested_data])

# Create box plots (5 property types in rows × 3 cities)
fig, axes = plt.subplots(5, 1, figsize=(14, 20))
# ... plotting code ...
```

### Step 8: Analysis & Interpretation (250-350 words)
Address:
1. **Methodology summary:** Similarity approach, factors considered
2. **Validation results:** MAE, MAPE, confidence in suggestions
3. **Suggested price patterns:** How they compare across cities and property types
4. **Factors most influential:** Which similarity factors had biggest impact
5. **Limitations:** Small samples for some property types, sentiment analysis accuracy
6. **Recommendations:** Which properties should hosts reconsider pricing for

## DELIVERABLES CHECKLIST
- [ ] Assumptions and decisions (including how missing prices were handled)
- [ ] Description of similarity methodology and weights
- [ ] One graph with 15 box plots (5 property types × 3 cities, grouped by property type)
- [ ] Result analysis and interpretation (250-350 words)
- [ ] Database updated with `price_suggestion` field for all properties without prices
- [ ] Validation metrics (if synthetic prices used)

## RISKS & MITIGATIONS

| Risk | Impact | Mitigation |
|------|--------|------------|
| No properties missing prices | Can't complete task | Create synthetic missing prices; document clearly |
| Poor sentiment analysis accuracy | Inaccurate suggestions | Use low weight (10%); validate impact |
| No similar properties found | Can't suggest price | Fallback to city/type median |
| Suggested prices unrealistic | Low confidence results | Validate against actual market; adjust weights |
| Computational expense | Slow execution | Optimize similarity calculation; use sampling for large datasets |

---

## SUMMARY OF KEY DECISIONS ACROSS ALL TASKS

### Consistency Decisions (Applied to All Tasks)
1. **Price Calculation:** 3 people, 7 nights, including cleaning_fee and extra_people charges
2. **Missing cleaning_fee:** Treat as $0.00 (included in nightly rate)
3. **Outlier Handling:** Keep all data, let box plots show outliers
4. **MongoDB Approach:** Use aggregation pipelines for efficiency

### Task-Specific Critical Decisions

| Task | Critical Decision | Rationale |
|------|------------------|-----------|
| A1 | Include small-sample property types | Task requirement, document limitation |
| A2 | Verify "24-hour check-in" amenity name | Low coverage suggests possible naming issue |
| A2 | Properties can be both wheelchair AND family | Real-world scenario |
| A3 | Create synthetic missing prices | Database has no missing prices currently |
| A3 | Use weighted K-NN with K=10 | Standard approach, robust to outliers |

### Quality Assurance
- Document all assumptions clearly at start of each analysis
- Validate calculations with sample manual checks
- Cross-reference results across tasks for consistency
- Report sample sizes with all statistics
- Note limitations in interpretations

---

**END OF ACTION PLANS**

*These action plans should be reviewed and approved before implementation.*
