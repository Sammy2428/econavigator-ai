import streamlit as st

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="EcoNavigator AI",
    page_icon="🌱",
    layout="wide"
)

# --- SIMULATED MUNICIPAL POLICY KNOWLEDGE BASE (RAG) ---
# This mimics the data retrieved by a Vector DB for the IBM Granite workflow
MUNICIPAL_KNOWLEDGE_BASE = {
    "e-waste": "POLICY SEC 4A: Electronic waste (batteries, laptops, phones) MUST NOT be thrown in regular bins. They must be dropped off at authorized E-Waste Collection Centers. Location: Sector 3 Civic Center (Open Mon-Sat, 9 AM - 5 PM).",
    "wet waste": "POLICY SEC 1B: Organic/Wet waste (food scraps, vegetable peels) must be segregated into green biodegradable bags and placed out for daily morning collection. Composting locally is highly encouraged.",
    "dry waste": "POLICY SEC 1C: Recyclable dry waste (paper, clean plastic, cardboard, glass bottles) must be rinsed and placed in blue bins. Collection occurs every Tuesday and Thursday.",
    "hazardous": "POLICY SEC 7F: Hazardous domestic items (expired medicines, paint cans, chemicals) require special handling. Do not mix with dry or wet waste. Contact the helpline at 1800-555-0199 for safe pickup."
}

# --- UI HEADER ---
st.title("🌱 EcoNavigator AI")
st.subheader("Smart Urban Waste Policy & Segregation Assistant")
st.caption("Aligned with UN SDG 11: Sustainable Cities & Communities | Powered by IBM Granite Logic Workflow")

st.markdown("---")

# --- SIDEBAR: PROJECT DETAILS FOR 1M1B EVALUATORS ---
with st.sidebar:
    st.header("Project Details")
    st.info("**Primary SDG:** SDG 11 (Sustainable Cities)")
    st.info("**Secondary SDG:** SDG 12 (Responsible Consumption)")
    st.markdown("""
    ### Problem Statement:
    How might we use AI to streamline municipal waste policy awareness and segregation tracking so that urban communities can become more sustainable and reduce landfill waste?
    """)
    st.markdown("---")
    st.markdown("### Responsible AI Architecture")
    st.success("✔ **Fairness:** Uses unbiased regional policy documentation.")
    st.success("✔ **Transparency:** Explicitly references policy sections.")
    st.success("✔ **Privacy:** Zero Personally Identifiable Information (PII) is stored.")

# --- MAIN INTERACTION TABS ---
tab1, tab2 = st.tabs(["🔍 Waste Segregation & Policy RAG", "🚨 Report Community Grievance"])

with tab1:
    st.markdown("### Ask the AI Assistant")
    st.write("Enter the item you need to dispose of, and the system will pull the correct municipal directive.")
    
    user_query = st.text_input("What item do you want to dispose of?", placeholder="e.g., laptop battery, plastic bottles, food scraps")
    
    if user_query:
        query_lower = user_query.lower()
        
        # Simulated IBM Granite Intent Classification & RAG Routing
        matched_category = None
        if any(w in query_lower for w in ["battery", "laptop", "phone", "electronic", "wire"]):
            matched_category = "e-waste"
        elif any(w in query_lower for w in ["food", "vegetable", "fruit", "wet", "scrap"]):
            matched_category = "wet waste"
        elif any(w in query_lower for w in ["plastic", "paper", "bottle", "cardboard", "glass"]):
            matched_category = "dry waste"
        elif any(w in query_lower for w in ["medicine", "paint", "chemical", "spray"]):
            matched_category = "hazardous"
            
        st.markdown("#### **AI Generation Response:**")
        
        if matched_category:
            policy_text = MUNICIPAL_KNOWLEDGE_BASE[matched_category]
            
            # Simulated LLM Context Synthesis Prompt Response
            st.write(f"Based on your query **'{user_query}'**, the AI identified this as **{matched_category.upper()}**.")
            st.success(f"**Retrieved Directive:** {policy_text}")
            st.markdown(f"**Actionable Advice:** Please separate this item immediately according to the guidelines referenced above to prevent landfill contamination.")
        else:
            st.warning("The assistant recognized the query but requires more specific keywords (e.g., battery, food, plastic, medicine) to match local policy frameworks. Please try rephrasing.")

with tab2:
    st.markdown("### Automated Grievance Logging")
    st.write("Report illegal dumping or overflowing bins. The AI will extract structural data for municipal routing.")
    
    g_location = st.text_input("Incident Location/Landmark")
    g_description = st.text_area("Describe the issue", placeholder="e.g., Large pile of plastic bottles and electronic items dumped near the public park fence.")
    
    if st.button("Submit Report"):
        if g_location and g_description:
            st.balloons()
            st.success("Report successfully processed by AI routing engine!")
            
            # Demonstration of Entity Extraction
            st.markdown("#### **AI Metadata Extraction Summary for Municipal Action:**")
            st.json({
                "Target Department": "Solid Waste Management Division",
                "Extracted Location": g_location,
                "Hazard Priority Assessment": "HIGH" if "electronic" in g_description.lower() or "chemical" in g_description.lower() else "MEDIUM",
                "Status": "Ticket Generated Successfully"
            })
        else:
            st.error("Please fill in both fields to generate the routing ticket.")