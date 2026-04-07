#!/usr/bin/env python3
"""
Verification script for Task A3 implementation
"""

from pymongo import MongoClient
from bson.decimal128 import Decimal128
import pandas as pd
import numpy as np

print("="*80)
print("TASK A3 VERIFICATION SCRIPT")
print("="*80)

# Connect to MongoDB
try:
    client = MongoClient("mongodb://AzureDiamond:hunter2@localhost:27017")
    db = client.sample_airbnb
    collection = db.listingsAndReviews_HW2_new
    print("\n✅ Connected to MongoDB")
except Exception as e:
    print(f"\n❌ Connection failed: {e}")
    exit(1)

# 1. Verify collection exists and has data
print("\n" + "="*80)
print("1. COLLECTION VERIFICATION")
print("="*80)
total_docs = collection.count_documents({})
print(f"Total documents in collection: {total_docs:,}")

if total_docs == 0:
    print("❌ ERROR: Collection is empty!")
    exit(1)

# 2. Check for missing prices
print("\n" + "="*80)
print("2. MISSING PRICES ANALYSIS")
print("="*80)

missing_price_count = collection.count_documents({
    '$or': [
        {'price': None},
        {'price': {'$exists': False}}
    ]
})

has_price_count = collection.count_documents({
    'price': {'$ne': None, '$exists': True}
})

print(f"Properties with prices: {has_price_count:,}")
print(f"Properties missing prices: {missing_price_count:,}")
print(f"Percentage missing: {missing_price_count/total_docs*100:.1f}%")

if missing_price_count == 0:
    print("❌ ERROR: No missing prices found! Wrong database?")
    exit(1)
else:
    print("✅ Missing prices found")

# 3. Check target cities
print("\n" + "="*80)
print("3. TARGET CITIES VERIFICATION")
print("="*80)

TARGET_CITIES = ['Hong Kong', 'Montreal', 'Barcelona']
TARGET_TYPES = ['Apartment', 'Guesthouse', 'Hostel', 'House', 'Townhouse']

for city in TARGET_CITIES:
    missing_in_city = collection.count_documents({
        'address.market': city,
        '$or': [{'price': None}, {'price': {'$exists': False}}]
    })
    total_in_city = collection.count_documents({'address.market': city})

    print(f"\n{city}:")
    print(f"  Total: {total_in_city}, Missing prices: {missing_in_city}")

    if missing_in_city == 0:
        print(f"  ⚠️  WARNING: No missing prices in {city}")

# 4. Check if price_suggestion field exists
print("\n" + "="*80)
print("4. PRICE SUGGESTIONS VERIFICATION")
print("="*80)

suggested_count = collection.count_documents({'price_suggestion': {'$exists': True}})
print(f"Properties with price_suggestion field: {suggested_count:,}")

if suggested_count > 0:
    print("✅ Price suggestions have been generated")

    # Check target cities and types
    for city in TARGET_CITIES:
        city_suggestions = collection.count_documents({
            'address.market': city,
            'price_suggestion': {'$exists': True}
        })
        print(f"  {city}: {city_suggestions} suggestions")

    # Sample suggested price
    sample = collection.find_one({'price_suggestion': {'$exists': True}})
    if sample:
        print(f"\nSample suggestion:")
        print(f"  Property: {sample.get('name', 'N/A')[:50]}")
        print(f"  Type: {sample.get('property_type')}")
        print(f"  City: {sample.get('address', {}).get('market')}")
        print(f"  Suggested Price: ${float(str(sample['price_suggestion'])):.2f}")
        if 'price_suggestion_metadata' in sample:
            print(f"  Method: {sample['price_suggestion_metadata'].get('method')}")
            print(f"  k: {sample['price_suggestion_metadata'].get('k')}")
            print(f"  Reference count: {sample['price_suggestion_metadata'].get('reference_count')}")
else:
    print("⚠️  WARNING: No price suggestions found. Need to run the notebook?")

# 5. Verify similarity calculation would work
print("\n" + "="*80)
print("5. SIMILARITY CALCULATION VERIFICATION")
print("="*80)

# Check if properties have required fields
sample_prop = collection.find_one({'$or': [{'price': None}, {'price': {'$exists': False}}]})

if sample_prop:
    print("Sample property missing price:")
    print(f"  Property type: {sample_prop.get('property_type', 'MISSING')}")
    print(f"  City: {sample_prop.get('address', {}).get('market', 'MISSING')}")
    print(f"  Accommodates: {sample_prop.get('accommodates', 'MISSING')}")
    print(f"  Bedrooms: {sample_prop.get('bedrooms', 'MISSING')}")
    print(f"  Bathrooms: {sample_prop.get('bathrooms', 'MISSING')}")
    print(f"  Amenities count: {len(sample_prop.get('amenities', []))}")

    # Check for reference properties
    ref_count = collection.count_documents({
        'property_type': sample_prop.get('property_type'),
        'address.market': sample_prop.get('address', {}).get('market'),
        'price': {'$ne': None, '$exists': True}
    })
    print(f"\n  Available reference properties (same type & city): {ref_count}")

    if ref_count < 10:
        print(f"  ⚠️  WARNING: Only {ref_count} reference properties available (k=10 requested)")
    else:
        print(f"  ✅ Sufficient reference properties")

# 6. Check visualization data
print("\n" + "="*80)
print("6. VISUALIZATION DATA CHECK")
print("="*80)

viz_pipeline = [
    {
        '$match': {
            'address.market': {'$in': TARGET_CITIES},
            'property_type': {'$in': TARGET_TYPES},
            'price_suggestion': {'$exists': True}
        }
    },
    {
        '$group': {
            '_id': {
                'city': '$address.market',
                'type': '$property_type'
            },
            'count': {'$sum': 1}
        }
    },
    {
        '$sort': {'_id.city': 1, '_id.type': 1}
    }
]

viz_data = list(collection.aggregate(viz_pipeline))

if len(viz_data) > 0:
    print("\nData availability for box plots:")

    # Create matrix view
    data_matrix = {}
    for item in viz_data:
        city = item['_id']['city']
        ptype = item['_id']['type']
        count = item['count']

        if city not in data_matrix:
            data_matrix[city] = {}
        data_matrix[city][ptype] = count

    # Print matrix
    print(f"\n{'Property Type':<15}", end="")
    for city in sorted(TARGET_CITIES):
        print(f"{city:>15}", end="")
    print()
    print("-" * 60)

    for ptype in TARGET_TYPES:
        print(f"{ptype:<15}", end="")
        for city in sorted(TARGET_CITIES):
            count = data_matrix.get(city, {}).get(ptype, 0)
            status = "✅" if count >= 10 else "⚠️" if count > 0 else "❌"
            print(f"{count:>12} {status} ", end="")
        print()

    print("\n✅ = Good sample size (n≥10)")
    print("⚠️  = Small sample (n<10)")
    print("❌ = No data")
else:
    print("❌ ERROR: No visualization data available!")

# 7. Summary
print("\n" + "="*80)
print("SUMMARY")
print("="*80)

issues = []
warnings = []

if total_docs == 0:
    issues.append("Collection is empty")
if missing_price_count == 0:
    issues.append("No properties with missing prices")
if suggested_count == 0:
    warnings.append("No price suggestions generated yet")
if suggested_count > 0 and len(viz_data) == 0:
    issues.append("Price suggestions exist but not for target cities/types")

if len(issues) > 0:
    print("\n❌ CRITICAL ISSUES:")
    for issue in issues:
        print(f"   - {issue}")

if len(warnings) > 0:
    print("\n⚠️  WARNINGS:")
    for warning in warnings:
        print(f"   - {warning}")

if len(issues) == 0 and len(warnings) == 0:
    print("\n✅ ALL CHECKS PASSED!")
    print("The Task A3 implementation appears correct.")
elif len(issues) == 0:
    print("\n⚠️  IMPLEMENTATION INCOMPLETE")
    print("Run the notebook to generate price suggestions.")
else:
    print("\n❌ IMPLEMENTATION HAS ISSUES")
    print("Please review the issues above.")

client.close()
