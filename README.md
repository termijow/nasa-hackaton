# AetherGo 🌍🚶‍♂️

**AetherGo** is a prototype app built in 48h for the NASA Space Apps Challenge.  
It helps urban citizens choose not only the *shortest route* but also the *healthiest one*, by combining NASA satellite data with local weather APIs.  

---
```bash
python -m venv venv
source venv/bin/activate  # En Windows es: venv\Scripts\activate
```
## 🚀 Project Roadmap

### Phase 1: Foundation (Day 1, Morning | Hours 1-8)

**Objective:** Build the technical skeleton and secure "NASA Relevance" (20%) + "Feasibility" (10%) as soon as possible.  

**Hours 1-2: Definition & Delegation**
- ✅ Select a test city (Madrid, Mexico City, or Los Angeles are great candidates with strong environmental challenges).  
- ✅ Define the main "health factor": **Air Quality (Aerosols)**.  
  - Secondary factor: **Temperature**.  
  - Noise discarded for prototype (too complex in 48h).  
- ✅ Assign roles:  
  - 1 Backend & APIs  
  - 1 Frontend & Maps  
  - 1 Narrative & Presentation  
  - 1 Flexible Support/Research  

**Hours 3-8: Connect to NASA & Visualize the Problem**
- Backend: Fetch **Aerosol Optical Depth (AOD)** from Terra/Aqua MODIS via [NASA EarthData](https://earthdata.nasa.gov/).  
- Backend: Get free **OpenWeatherMap API key** for live temperature.  
- Frontend: Launch a basic **Streamlit** app.  
- **Milestone:** An interactive map (via `streamlit-folium` or `pydeck`) showing the chosen city with NASA aerosol data as a heatmap overlay.  

---

### Phase 2: Core Innovation (Day 1, Afternoon | Hours 9-20)

**Objective:** Build the central functionality addressing "Impact" (30%) + "Creativity" (30%).  

**Hours 9-16: The "Healthy Route" Algorithm**
- Backend: Implement a routing engine.  
  - Easy option: Google Directions API.  
  - Open-source option: GraphHopper.  
- Backend: Define a **Health Index formula**:

Health Index = (Weight_Aerosols * Normalized_Aerosol_Value)
+ (Weight_Temperature * Normalized_Temperature_Value)

- Backend: Find the healthiest route:  
1. Get the shortest route.  
2. Create a grid of nearby points.  
3. Request alternative routes via those points.  
4. Compare accumulated Health Index vs. shortest route.  

**Hours 17-20: Integration & Interactive Demo**
- Frontend: Connect everything to Streamlit UI.  
- User flow:  
- Input start & destination.  
- Display both:  
  - Shortest Route (red).  
  - Healthiest Route (green).  
- Show comparison.  

**Milestone:** A functional demo showing the difference between Route A vs. Route B.  

---

### Phase 3: Winning Narrative (Day 2, Morning + Afternoon | Hours 21-48)

**Objective:** Focus on "Presentation" (10%) and communicate "Impact" (30%).  

**Hours 21-30: Craft the Impact Message**
- Presentation: Build key message with numbers:  
> "In Madrid, our healthier route was 3 minutes longer, but reduced exposure to harmful aerosols by an estimated **30%**."  
- Frontend: Display metrics in UI:  
- Route A (Shortest): *1.5 km, 15 min, Health Index: 65/100*.  
- Route B (Healthiest): *1.8 km, 18 min, Health Index: 95/100*.  

**Hours 31-42: Video Production & Documentation**
- Presentation: Write 2-min script. Recommended structure:  
- 0–20s: Team intro + global problem.  
- 20–80s: Live demo of app.  
- 80–110s: Explain "the magic" (NASA aerosols + local data → unique health index).  
- 110–120s: Future vision & human impact.  
- Tech: Clean code, add comments, finalize **README.md**.  

**Hours 43-48: Final Delivery**
- Write final project description (≤ 500 words).  
- Verify requirements: video, repo, tech list, screenshots.  
- ✅ Submit & rest! 🎉  

---

## 🛠️ Tech Stack
- **Data Sources:** NASA EarthData (MODIS AOD), OpenWeatherMap  
- **Backend:** Python, NASA APIs, GraphHopper/Google Directions  
- **Frontend:** Streamlit, Folium / Pydeck  
- **Presentation:** Video (2 min), GitHub repository, README  

---

## 📊 Example Output
- **Route A (Shortest):** 1.5 km | 15 min | Health Index 65/100  
- **Route B (Healthiest):** 1.8 km | 18 min | Health Index 95/100  
- **Impact:** ~30% lower exposure to aerosols 🌱  

---

## 📽️ Final Pitch (2-min Video Structure)
1. Team intro + problem.  
2. Demo of app (map, routes, comparison).  
3. NASA data + unique health index explained.  
4. Vision: scaling to more cities, improving urban health.  

---

## 🌟 Key Takeaway
AetherGo shows how **NASA satellite data** can be transformed into **human impact**: helping people breathe cleaner air on their daily walks.  

---

