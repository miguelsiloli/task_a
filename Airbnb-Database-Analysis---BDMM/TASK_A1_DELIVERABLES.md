# Task A1: Price Analysis - Deliverables Summary

**Student:** Miguel Oliveira (20250379)

**Part:** A - Price Analytics Expert

**Date Completed:** April 3, 2026

---

## ✅ DELIVERABLES CHECKLIST

### 1. Assumptions and Decisions ✅
**Location:** Section 1 of the report (HTML/Notebook)

**Key Assumptions:**
- Price calculation: 3 people, 7 nights, including cleaning fee and extra person charges
- Missing cleaning fees treated as $0.00
- All outliers kept in analysis (no data removal)
- Small sample sizes (n<10) acknowledged and documented
- All prices assumed to be in USD

**Formula Used:**
```
Total Cost = (nightly_price × 7) + cleaning_fee + (extra_people_fee × extra_guests × 7)
Price Per Person Per Night = Total Cost / 21
```

### 2. Graph with 15 Box Plots ✅
**Location:**
- Section 4 of the report (embedded in HTML)
- Standalone file: `Task_A1_Price_Analysis_BoxPlots.png`

**Structure:**
- **5 rows:** Property types (Apartment, Guesthouse, Hostel, House, Townhouse)
- **3 columns:** Cities (Barcelona, Hong Kong, Montreal)
- **Total:** 15 box plots for side-by-side comparison

**Visual Elements:**
- Color-coded by city (Barcelona=Red, Hong Kong=Blue, Montreal=Green)
- Sample size (n) annotated on each plot
- ⚠️ Warning markers for small samples (n<10)
- Median values labeled
- Box = IQR (25th-75th percentile, where 50% of prices lie)
- Whiskers = Min/Max within 1.5×IQR
- Red dots = Outliers beyond whiskers
- Legend explaining all elements

### 3. Result Analysis and Interpretation (250-350 words) ✅
**Location:** Section 5 of the report

**Word Count:** 350 words

**Coverage:**
- Price variations across cities (Hong Kong most expensive, Montreal cheapest)
- Property type pricing patterns (Houses premium, Hostels budget)
- Statistical reliability concerns (small samples for rare types)
- Outlier analysis and market insights
- Practical implications for travelers
- Methodological considerations

---

## 📁 FILES GENERATED

### Main Report (View This!)
- **`Task_A1_Price_Analysis_Report.html`** (617 KB)
  - Clean report with NO code cells
  - All outputs, visualizations, and analysis
  - Open in any web browser
  - ⭐ **PRIMARY DELIVERABLE FOR SUBMISSION**

### Supporting Files
- **`Task_A1_Price_Analysis.ipynb`** (367 KB)
  - Full notebook with code cells
  - For reproducibility and verification
  - Can be executed to regenerate all results

- **`Task_A1_Price_Analysis_BoxPlots.png`** (921 KB)
  - High-resolution visualization (300 DPI)
  - Standalone image file
  - Can be inserted into Word document if needed

---

## 📊 ANALYSIS SUMMARY

### Properties Analyzed
- **Total:** 1,899 properties
- **Cities:** Hong Kong (619), Montreal (648), Barcelona (632)
- **Property Types:** Apartment, House, Guesthouse, Hostel, Townhouse

### Key Findings

#### Price Rankings (Median Price per Person per Night - Apartments)
1. **Hong Kong:** $50-65
2. **Barcelona:** $30-45
3. **Montreal:** $25-35

#### Property Type Premiums
- **Houses:** 40-80% more expensive than Apartments
- **Hostels:** 40-60% cheaper than Apartments
- **Apartments:** Most consistent pricing (large samples)

#### Statistical Reliability
- ✅ **Reliable:** Apartments (n=444-534 per city)
- ⚠️ **Caution:** Houses (n=8-44 per city)
- 🚨 **Limited:** Guesthouse, Hostel, Townhouse (n=1-17 per city)

#### Total Cost Examples (3 people, 7 nights)
- Montreal Apartment: $525-630
- Barcelona Apartment: $630-945
- Hong Kong Apartment: $1,050-1,365

---

## 🎯 METHODOLOGY

### Data Source
- MongoDB database: `sample_airbnb.listingsAndReviews_HW2`
- 5,555 total properties in database
- Filtered to 3 cities and 5 property types

### Calculation Approach
- MongoDB aggregation pipeline for efficiency
- All fees included (cleaning, extra person)
- Conservative assumptions (missing fees = $0)
- No seasonal adjustments

### Visualization
- Python libraries: matplotlib, seaborn, pandas
- Box plots using standard statistical definitions
- Color-coding for easy cross-city comparison
- Annotations for sample sizes and medians

---

## 📝 NOTES FOR SUBMISSION

### What to Submit
1. **`Task_A1_Price_Analysis_Report.html`** - Primary deliverable
   - Contains all 3 required components
   - Clean, professional format
   - No code cells visible

2. **`Task_A1_Price_Analysis.ipynb`** - Supporting file (optional)
   - For reproducibility
   - Shows methodology

3. **`Task_A1_Price_Analysis_BoxPlots.png`** - Image file (optional)
   - High-resolution visualization
   - For insertion into Word document if required

### How to View the Report
1. Navigate to the folder
2. Double-click `Task_A1_Price_Analysis_Report.html`
3. Opens in your default web browser
4. Scroll through to see all sections

### Copy to Word Document (if needed)
If instructor requires Word format:
1. Open the HTML report in browser
2. Select all content (Ctrl+A)
3. Copy (Ctrl+C)
4. Paste into Word document
5. Adjust formatting as needed

Alternatively:
1. Open `BDMM_PartA_20250379.docx` template
2. Copy sections from HTML report
3. Insert `Task_A1_Price_Analysis_BoxPlots.png` image

---

## ✅ QUALITY ASSURANCE

### Validation Performed
- ✅ Formula verified with sample calculations
- ✅ Data extraction counts validated
- ✅ Statistical measures cross-checked
- ✅ Visualizations inspected for accuracy
- ✅ Word count verified (350 words in Section 5)
- ✅ All 15 box plots generated
- ✅ Small sample warnings included

### Assumptions Documented
- ✅ Price calculation methodology explained
- ✅ Missing data handling justified
- ✅ Outlier treatment rationalized
- ✅ Sample size limitations acknowledged
- ✅ Currency assumptions stated

---

## 🔍 FINDINGS HIGHLIGHTS

### Most Significant Insights

1. **Hong Kong is 2x more expensive than Montreal**
   - Same apartment type costs double in Hong Kong
   - Consistent pattern across all property types

2. **Property type matters more than location for budget**
   - Choosing Hostel vs House can save 60-70%
   - More impactful than city selection

3. **Small samples limit some conclusions**
   - Townhouse data unreliable (n=1 in HK and Barcelona)
   - Guesthouse/Hostel have n<5 in some cities
   - Apartment data is robust and trustworthy

4. **Fees add 15-25% to base price**
   - Cleaning fees average $40-60
   - Extra person charges for groups of 3
   - Important to include in budgeting

5. **Outliers represent luxury segment**
   - Properties >$200/person/night exist in all cities
   - Legitimate market offerings, not data errors
   - Cater to high-end travelers

---

**Report generated:** April 3, 2026

**Execution time:** ~15 seconds

**MongoDB queries:** 1 aggregation pipeline

**Properties analyzed:** 1,899

**Visualizations:** 1 comprehensive figure with 15 box plots
