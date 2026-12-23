# KISAN SETHU - UI SCREENS & FEATURE MAPPING

## 📲 SCREEN-BY-SCREEN IMPLEMENTATION GUIDE

Based on the provided mockups, here's how each feature is implemented:

---

## 1️⃣ HOME DASHBOARD SCREEN
**File**: [client/src/pages/HomePage.tsx](client/src/pages/HomePage.tsx)

### Features Displayed:
```
┌─────────────────────────────────┐
│  AgriSmart Dashboard            │
│  Good Afternoon, Rahul!         │
├─────────────────────────────────┤
│  🌡️ Weather Card                │
│  28°C, Cloudy                   │
│  Location: Rural, Punjab        │
│                                  │
│  ✅ Quick Access Buttons:        │
│  • MSP Market (Live Rates)       │
│  • Disease Scan                  │
│  • Transport Booking             │
│  • Government Schemes            │
│  • Profit Calculator             │
│  • Warehouse/Storage             │
│  • Crop Intelligence             │
│  • Community Chat                │
└─────────────────────────────────┘
```

### Implementation Details:
```typescript
// Core Components
- Weather Widget: Fetches from OpenWeather API
- MSP Card: Displays current market prices
- Quick Links: Navigation to all major modules
- Alerts Section: Crop disease warnings, scheme notifications
- User Greeting: Personalized with user's first name
```

### Data Flow:
```
User Login 
    ↓
Fetch Weather (Location-based)
    ↓
Fetch Market Prices (User's region)
    ↓
Fetch Alerts (From user's disease history & regional data)
    ↓
Display Dashboard
```

---

## 2️⃣ DISEASE DETECTION SCREEN
**File**: [client/src/pages/DiseaseDetectionPage.tsx](client/src/pages/DiseaseDetectionPage.tsx)

### Features:
```
┌──────────────────────────────────┐
│  Disease Scan (Blue Card)        │
│  "Upload photo to identify       │
│   crop issues"                   │
├──────────────────────────────────┤
│  📸 Image Upload Button          │
│  ┌────────────────────────────┐  │
│  │   [Selected Image Preview] │  │
│  └────────────────────────────┘  │
│                                   │
│  🔍 ANALYZING...                 │
│  └─> Sending to GPT-4 Vision    │
│                                   │
│  DETECTION RESULTS:              │
│  ┌────────────────────────────┐  │
│  │ Early Blight (Alternaria)  │  │
│  │ Confidence: 87%            │  │
│  │ Severity: MODERATE 🟠      │  │
│  │ Affected Crop: Tomato      │  │
│  │                             │  │
│  │ Symptoms:                  │  │
│  │ Dark concentric spots on   │  │
│  │ leaves, progressive damage │  │
│  │                             │  │
│  │ Treatment:                 │  │
│  │ 1. Chemical: Mancozeb      │  │
│  │ 2. Organic: Neem oil       │  │
│  │ 3. Remove infected leaves  │  │
│  │                             │  │
│  │ Prevention:                │  │
│  │ • Crop rotation            │  │
│  │ • Proper plant spacing     │  │
│  │ • Avoid overhead watering  │  │
│  └────────────────────────────┘  │
│                                   │
│  [Ask Chatbot] [Save Result]    │
└──────────────────────────────────┘
```

### AI Processing Pipeline:
```python
# Step 1: Image Upload & Validation
Input Image (JPG/PNG)
    ↓
Compress to <5MB
    ↓
Validate format & dimensions (224x224 minimum)
    ↓

# Step 2: Convert to Base64
Image Bytes → Base64 String
    ↓

# Step 3: Send to GPT-4 Vision
{
  "model": "gpt-4o",
  "messages": [
    {
      "role": "system",
      "content": "You are expert plant pathologist..."
    },
    {
      "role": "user",
      "content": [
        {"type": "text", "text": "Analyze this plant image..."},
        {"type": "image_url", "image_url": {"url": imageBase64}}
      ]
    }
  ],
  "response_format": {"type": "json_object"}
}
    ↓

# Step 4: Parse JSON Response
{
  "diseaseName": "Early Blight",
  "confidence": 87,
  "severity": "Moderate",
  "affectedCrop": "Tomato",
  "symptoms": "...",
  "treatment": "...",
  "prevention": "..."
}
    ↓

# Step 5: Store in Database
diseaseScans table:
- image_data (first 200 chars)
- disease_name
- confidence
- severity
- affected_crop
- symptoms
- treatment
- prevention
- created_at
    ↓

# Step 6: Display Results
Show colored severity indicator
Highlight key information
Provide follow-up chat link
```

### API Endpoint:
```typescript
POST /api/disease/detect
Content-Type: application/json

Request Body:
{
  "imageBase64": "data:image/jpeg;base64,/9j/4AAQ...",
  "userId": 123
}

Response:
{
  "scanId": 456,
  "diseaseName": "Early Blight (Alternaria solani)",
  "confidence": 87,
  "severity": "Moderate",
  "affectedCrop": "Tomato",
  "symptoms": "...",
  "treatment": "...",
  "prevention": "...",
  "conversationId": 789
}
```

---

## 3️⃣ DISEASE CHAT SCREEN
**File**: [client/src/pages/ChatPage.tsx](client/src/pages/ChatPage.tsx)

### Features:
```
Farmer: "My tomato leaves are yellow. What should I do?"
    ↓
AI Assistant: "Yellow leaves on tomato can indicate several issues:
  
  1. NITROGEN DEFICIENCY (Most common)
     - Lower leaves turn yellow first
     - Solution: Apply 10kg urea per acre
  
  2. FUNGAL INFECTION
     - Irregular yellow patches
     - Solution: Spray Propiconazole 25% 
  
  3. PEST DAMAGE
     - Whiteflies or spider mites
     - Solution: Neem oil spray

  Based on your region (Punjab) and current weather,
  I'd recommend checking soil nitrogen first.
  
  Do you see any spots or webbing on leaves?"

Farmer: "Yes, there are small spots"
    ↓
AI: "This sounds like Septoria Leaf Spot.
  - Chemical: Chlorothalonil (fungicide)
  - Organic: Bacillus subtilis biocontrol
  - Cost: ₹200-500 per acre
  
  Buy pesticide: [Link to marketplace]"
```

### Chat Architecture:
```
┌─────────────────────────────────┐
│  Disease Q&A Chat               │
├─────────────────────────────────┤
│                                 │
│  Assistant: "How can I help?"   │
│                                 │
│  User: "Leaf spots on crop"     │
│                                 │
│  Assistant: "This could be...   │
│   [Full diagnosis]              │
│                                 │
│  User: "What's the cost?"       │
│                                 │
│  Assistant: "Treatment options: │
│   1. Chemical: ₹300             │
│   2. Organic: ₹450              │
│   [Buy Now Button]              │
│                                 │
├─────────────────────────────────┤
│  [Input Field] [Send Button]    │
└─────────────────────────────────┘
```

### System Prompt (Expert Agricultural AI):
```
You are an expert agricultural assistant with 50+ years 
of combined farming knowledge. You specialize in:

1. Plant Disease Identification & Treatment
   - Fungal diseases (powdery mildew, leaf spots, blights)
   - Bacterial infections (bacterial wilt, blight)
   - Viral infections (mosaic, leaf curl)
   - Pest damage (insects, mites, whiteflies)
   - Nutrient deficiencies (N, P, K, Mg, Zn)

2. Indian Crop Management
   - Major crops: Rice, Wheat, Cotton, Sugarcane, 
     Tomato, Potato, Chili, Onion
   - Regional variations in disease prevalence
   - Seasonal disease patterns
   - Government-approved treatments

3. Cost-Benefit Analysis
   - Chemical vs. Organic costs
   - Prevention vs. Treatment ROI
   - Market prices for treatments
   - Timing optimization

RESPONSE GUIDELINES:
- Always provide 2-3 treatment options
- Include cost estimates for Indian markets
- Mention prevention for future
- Ask clarifying questions if needed
- Give actionable, step-by-step instructions
```

---

## 4️⃣ MARKET PRICES SCREEN
**File**: [client/src/pages/MarketplacePage.tsx](client/src/pages/MarketplacePage.tsx)

### Mockup Layout:
```
┌──────────────────────────────────┐
│  MSP Market - Live Rates          │
├──────────────────────────────────┤
│  📊 Paddy (Rice) - All time      │
│                                  │
│  Andhra Pradesh       ₹2,100     │
│  Telangana            ₹2,250 ⭐  │
│  Tamil Nadu           ₹2,180     │
│  Karnataka            ₹2,300 🏆  │
│  Punjab               ₹2,050     │
│                                  │
│  📈 Your farm location: AP       │
│  📍 Best Price: Karnataka        │
│  💰 Additional profit if selling │
│     in Karnataka: ₹200/quintal   │
│                                  │
│  [Compare States] [View Trends]  │
│  [Book Transport] [Find Warehouse]
└──────────────────────────────────┘
```

### Data Structure:
```typescript
interface MarketPrice {
  cropName: string;
  state: string;
  currentPrice: number;
  prevPrice: number;
  change: number;  // percentage
  quality: string;  // A Grade, B Grade
  lastUpdated: Date;
}

interface PriceComparison {
  crop: string;
  userLocation: string;
  userPrice: number;
  bestState: string;
  bestPrice: number;
  profitGain: number;
  transportCost: number;
  netGain: number;
}
```

### Data Source:
```
✓ Government e-NAM (National Agriculture Market)
  https://enam.gov.in/

✓ State Agricultural Marketing Boards
  - APMC Hyderabad (AP)
  - Punjab Mandi (Punjab)
  - SAFAL Delhi (North India)

✓ API Integration:
  POST /api/market/prices
  Response:
  {
    "crop": "Paddy",
    "states": [
      {"state": "AP", "price": 2100},
      {"state": "Telangana", "price": 2250},
      ...
    ],
    "bestState": "Karnataka",
    "bestPrice": 2300
  }
```

---

## 5️⃣ TRANSPORT BOOKING SCREEN
**File**: [client/src/pages/TransportPage.tsx](client/src/pages/TransportPage.tsx)

### Features:
```
┌────────────────────────────────────┐
│  Transport Booking                 │
├────────────────────────────────────┤
│  FROM: Vikarabad, AP               │
│  TO: Belgaum, Karnataka            │
│                                     │
│  Crop: Paddy                       │
│  Quantity: 50 quintals             │
│                                     │
│  📍 TRANSPORT OPTIONS:             │
│                                     │
│  1️⃣ Mini Truck (2-3 ton)          │
│  Cost: ₹1,500/quintal             │
│  Time: 8 hours                     │
│  [Book Now] [Track Live]           │
│                                     │
│  2️⃣ Full Truck (10-12 ton)        │
│  Cost: ₹900/quintal               │
│  Time: 8 hours                     │
│  [Book Now] [Track Live]           │
│                                     │
│  3️⃣ Tractor-Trailer (2-4 ton)    │
│  Cost: ₹1,200/quintal             │
│  Time: 10 hours                    │
│  [Book Now] [Track Live]           │
│                                     │
│  💰 COST BREAKDOWN:                │
│  Product: ₹100,000                │
│  Transport: ₹7,500                │
│  Storage (2 days): ₹500           │
│  ─────────────────────             │
│  Final Profit: ₹92,000            │
│                                     │
│  [GOV. LOGISTICS] [PRIVATE FLEET] │
└────────────────────────────────────┘
```

### API Integration:
```
POST /api/transport/quote
{
  "origin": "Vikarabad, AP",
  "destination": "Belgaum, Karnataka",
  "crop": "Paddy",
  "quantity": 50,  // quintals
  "date": "2026-08-15"
}

Response:
{
  "quotes": [
    {
      "provider": "Mini Truck",
      "capacity": 3,  // tons
      "costPerQuintal": 1500,
      "totalCost": 75000,
      "eta": "8 hours",
      "rating": 4.5
    },
    ...
  ],
  "bestOption": {
    "type": "Full Truck",
    "costPerQuintal": 900,
    "netProfit": 92000
  }
}
```

---

## 6️⃣ PROFIT CALCULATOR SCREEN

### Mockup:
```
┌────────────────────────────────────┐
│  Advanced Budget & Profit Calculator│
├────────────────────────────────────┤
│  INCOME                            │
│  ─────────────────────────────────│
│  Harvest sale: ₹2,500.00          │
│  Apple juice: ₹788.00             │
│  Donation: ₹500.00                │
│  Field Lease: ₹500.00             │
│  Grape juice: ₹500.68             │
│  Hay: ₹200.00                     │
│  Tractor rent: ₹2,000.00          │
│  ─────────────────────────────────│
│  Total Income: ₹6,988.68          │
│                                    │
│  EXPENSES                          │
│  ─────────────────────────────────│
│  Farm rent: ₹500.00               │
│  Electricity bills: ₹2,500.00     │
│  Farm rent: ₹255.00               │
│  Tractor rent: ₹289.00            │
│  Vehicle oil: ₹966.00             │
│  Vehicle repair: ₹586.00          │
│  Worker salary: ₹256.00           │
│  Worker's lunch: ₹258.00          │
│  ─────────────────────────────────│
│  Total Expenses: ₹5,610.00        │
│                                    │
│  💰 NET PROFIT: ₹1,378.68         │
│                                    │
│  [Add Item] [Edit] [Export]       │
└────────────────────────────────────┘
```

### Implementation Formula:
```python
def calculate_profit(farmer_data):
    # INPUTS (per acre or farm)
    total_revenue = (
        crop_yield * market_price +  # Primary crop sales
        byproduct_income +           # Secondary products
        lease_income                 # Rental income
    )
    
    # COSTS
    input_costs = (
        seed_cost +
        fertilizer_cost +
        pesticide_cost +
        labor_cost +
        irrigation_cost
    )
    
    operational_costs = (
        equipment_rent +
        electricity +
        fuel +
        maintenance +
        insurance
    )
    
    transport_storage_costs = (
        transport_cost +
        storage_cost +
        handling_charges +
        packaging
    )
    
    market_charges = (
        commision +
        loading_charges
    )
    
    # CALCULATION
    gross_profit = total_revenue - input_costs
    operational_profit = gross_profit - operational_costs
    net_profit = operational_profit - (transport_storage_costs + market_charges)
    
    # METRICS
    roi = (net_profit / input_costs) * 100
    cost_of_production = input_costs / crop_yield
    
    return {
        "total_revenue": total_revenue,
        "total_costs": (input_costs + operational_costs + 
                       transport_storage_costs + market_charges),
        "gross_profit": gross_profit,
        "net_profit": net_profit,
        "roi": roi,
        "cost_per_unit": cost_of_production
    }
```

---

## 7️⃣ WAREHOUSE FINDER SCREEN

### Features:
```
┌────────────────────────────────────┐
│  Warehouse Finder                  │
├────────────────────────────────────┤
│  📍 Your location: Vikarabad, AP   │
│  📦 Searching nearby warehouses... │
│                                    │
│  🏭 WAREHOUSE RESULTS:             │
│                                    │
│  1. AP Agricultural Warehouse     │
│     Location: 5 km away           │
│     Storage: Cold Storage         │
│     Capacity: 500 tons            │
│     Cost: ₹50/day per ton         │
│     Facility: Climate controlled  │
│     [Book Now]                    │
│                                    │
│  2. Farmer Co-op Storage Center   │
│     Location: 8 km away           │
│     Storage: Open Storage         │
│     Capacity: 200 tons            │
│     Cost: ₹25/day per ton         │
│     Facility: Basic facility      │
│     [Book Now]                    │
│                                    │
│  3. Government Grain Market       │
│     Location: 12 km away          │
│     Storage: Climate controlled   │
│     Capacity: 1000 tons           │
│     Cost: ₹40/day per ton         │
│     Facility: 24/7 security       │
│     [Book Now]                    │
│                                    │
│  [Map View] [Filter By Cost]      │
└────────────────────────────────────┘
```

### Data Model:
```typescript
interface Warehouse {
  id: number;
  name: string;
  location: string;
  lat: number;
  lng: number;
  storageType: "cold" | "open" | "climate_controlled";
  capacity: number;  // tons
  costPerTon: number;  // ₹ per day
  rating: number;
  facilities: string[];
  availableNow: boolean;
}

interface WarehouseBooking {
  id: number;
  userId: number;
  warehouseId: number;
  cropType: string;
  quantity: number;  // tons
  startDate: Date;
  endDate: Date;
  totalCost: number;
  status: "pending" | "confirmed" | "in_storage" | "closed";
}
```

---

## 8️⃣ FARMER PROFILE SCREEN
**File**: [client/src/pages/ProfilePage.tsx](client/src/pages/ProfilePage.tsx)

### Mockup:
```
┌────────────────────────────────────┐
│  Rahul Singh                       │
│  Rural, Punjab                     │
│                                    │
│  📊 FARM SUMMARY                   │
│  12 Acres | 5 Crops | ₹2.1L       │
│                                    │
│  🌾 MY LAND                        │
│  3 plots registered                │
│  [View Details]                    │
│                                    │
│  🌱 MY CROPS                       │
│  Wheat, Paddy, Tomato             │
│  [Manage Crops]                    │
│                                    │
│  📦 MY ORDERS                      │
│  2 active orders                   │
│  [Track Orders]                    │
│                                    │
│  🏭 MY STORAGE                     │
│  15 qtl stored                     │
│  [Manage Storage]                  │
│                                    │
│  💰 PAYMENTS                       │
│  Last: ₹12,500                     │
│  [View History]                    │
│                                    │
│  🌐 LANGUAGE                       │
│  English / Telugu                  │
│  [Change Language]                 │
│                                    │
│  💬 HELP & SUPPORT                 │
│  Chat with expert                  │
│  [Start Chat]                      │
│                                    │
│  ⚙️ SETTINGS                       │
│  [App Preferences]                 │
│                                    │
│  ❌ SIGN OUT                       │
└────────────────────────────────────┘
```

### User Data Structure:
```typescript
interface FarmerProfile {
  id: number;
  name: string;
  phone: string;
  email?: string;
  location: string;
  lat: number;
  lng: number;
  farmSize: string;  // "Small/Medium/Large"
  cropTypes: string[];  // ["Wheat", "Paddy", "Tomato"]
  languages: string[];  // ["English", "Telugu", "Hindi"]
  
  // Statistics
  totalScans: number;
  totalOrders: number;
  totalTransport: number;
  totalStorageUsed: number;
  
  // History
  diseaseHistory: DiseaseHistory[];
  orderHistory: Order[];
  transactionHistory: Transaction[];
}
```

---

## 9️⃣ DISEASE HISTORY SCREEN

### Features Tracking:
```
┌────────────────────────────────────┐
│  Plantings & Harvests              │
├────────────────────────────────────┤
│                                    │
│  ✅ Beans, Lima (F002-09/03/2021) │
│  Status: Planted                   │
│  Field: F002                       │
│  Crop: Beans (Lima)                │
│  Date: 09/03/2021                  │
│  Quantity: 47.0                    │
│  Harvest Date: 13/05/2021          │
│  Notes: [View]                     │
│                                    │
│  ⚠️ Beans, Lima (F001-06/04/2021) │
│  Status: Harvested                 │
│  Field: F001                       │
│  Crop: Beans (Lima)                │
│  Date: 06/04/2021                  │
│  Quantity: 588.0                   │
│  Harvest Date: 10/06/2021          │
│  Notes: [View]                     │
│                                    │
│  🌱 Beans, Lima (F001-06/04/2021) │
│  Status: Planted                   │
│  Field: F001                       │
│  [+] ADD NEW                       │
│                                    │
│  [Timeline View] [Export Data]     │
└────────────────────────────────────┘
```

---

## 🔄 COMPLETE USER JOURNEY

### Workflow Example: Early Blight Detection & Treatment

```
1. FARMER NOTICE
   └─> "I see spots on my tomato leaves"

2. OPEN APP
   └─> Navigate to "Disease Scan"

3. UPLOAD IMAGE
   └─> Camera/Gallery → Select tomato leaf image
   └─> App compresses to <5MB

4. AI ANALYSIS
   └─> Send to GPT-4 Vision API
   └─> System Prompt: "Analyze this crop for diseases..."
   └─> Response: Early Blight, 87% confidence, Moderate severity

5. VIEW RESULTS
   └─> Disease name: Early Blight (Alternaria solani)
   └─> Confidence: 87%
   └─> Severity: MODERATE (Orange indicator)
   └─> Symptoms: Yellow-brown concentric rings on leaves
   └─> Treatment: 
       • Mancozeb fungicide 2kg/ha
       • Neem oil spray (organic)
       • Remove infected leaves
   └─> Prevention: Crop rotation, proper spacing, avoid overhead watering

6. ASK CHATBOT
   └─> Farmer: "Where to buy Mancozeb nearby?"
   └─> AI: "You can buy from..."
   └─> [Link to marketplace]

7. BOOK TRANSPORT (Optional)
   └─> If planning to sell affected crop
   └─> App calculates best state to sell
   └─> Books transport with savings calculation

8. SAVE FOR HISTORY
   └─> Disease scan stored in database
   └─> Timeline of all detections
   └─> Track disease progression

9. GET NOTIFICATIONS
   └─> Weather alert: "Humidity high, fungal disease risk"
   └─> Scheme alert: "New crop insurance scheme available"
```

---

## 🎨 UI/UX DESIGN PRINCIPLES

### Color Coding System
```
🟢 GREEN: Healthy crops, mild status, good prices
🟡 YELLOW: Caution, moderate disease severity
🟠 ORANGE: Warning, moderate-severe status
🔴 RED: Critical, urgent action needed
🟣 PURPLE: Critical severity, immediate intervention
```

### Severity Indicators
```
Mild: Green background, "Mild" label
Moderate: Orange background, "Moderate" label
Severe: Red background, "Severe" label
Critical: Purple background, "Critical" label
```

### Typography
```
Heading 1 (24px, Bold): Page titles
Heading 2 (18px, Bold): Section headers
Body (14px, Regular): Content text
Small (12px, Regular): Secondary info
```

### Button Styling
```
Primary: Green background, white text
Secondary: White background, green border
Danger: Red background, white text
Disabled: Gray background, gray text
```

---

## 📈 PERFORMANCE METRICS

### API Response Times
```
Disease Detection: 2-3 seconds (GPT-4 Vision)
Market Prices: <500ms (cached)
Weather Data: <200ms (API)
Chat Responses: 1-2 seconds (streaming)
Database Queries: <100ms (optimized)
```

### Page Load Times
```
Home Dashboard: <2 seconds
Disease Detection: <1 second
Chat: <1.5 seconds
Profile: <1.5 seconds
Market Prices: <1 second
```

---

## 🔐 DATA PRIVACY

### User Data Collected
```
✓ Phone number (verified via OTP)
✓ Location (optional, for weather & warehouse search)
✓ Farm size & crop types
✓ Disease scan images (stored encrypted)
✓ Chat messages
✓ Transaction history
```

### Data Protection
```
✓ HTTPS encryption for all API calls
✓ PostgreSQL connection pooling with SSL
✓ Image data anonymized after processing
✓ OTP-based authentication
✓ Session timeout after 30 minutes
✓ No data sharing with third parties
✓ Compliance with Indian Data Protection Act
```

---

**Version**: 1.0.0  
**Last Updated**: 2026-07-27  
**Status**: MVP Ready for Beta Testing
