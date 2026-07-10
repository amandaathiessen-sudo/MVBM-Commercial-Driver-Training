# -*- coding: utf-8 -*-
"""
Mountain View Building Materials (MVBM)
Employee Training & Certification Portal

To run this application locally:
1. Install requirements:
   pip install streamlit pandas
2. Run the application:
   streamlit run app.py

To deploy via GitHub to Streamlit Community Cloud:
1. Push this 'app.py' and your logo '2026MVBM-LOGO_full white.png' to a GitHub repository.
2. Log in to Streamlit Community Cloud (https://share.streamlit.io).
3. Click "New app", select your repository, branch, and 'app.py' as the main file path.
4. Click "Deploy".
"""

import streamlit as st
import pandas as pd
import datetime
import os

# Set page configuration - Responsive mobile-friendly setup
st.set_page_config(
    page_title="MVBM Training & Certification",
    page_icon="🪵",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Hide Streamlit Default Hamburger Menu and Footer for professional custom look
hide_style = """
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
.stApp {
    background-color: #0d172a;
    color: #f1f5f9;
}
/* Touch-friendly buttons */
div.stButton > button:first-child {
    background-color: #ff6b00;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 0.75rem 1.5rem;
    font-size: 1.1rem;
    font-weight: bold;
    width: 100%;
    margin-top: 1rem;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
    transition: all 0.2s ease-in-out;
}
div.stButton > button:first-child:hover {
    background-color: #e05e00;
    border: none;
}
/* Radio buttons list touch padding */
div[data-testid="stRadio"] > div {
    background-color: #1e293b;
    padding: 1rem;
    border-radius: 8px;
    border: 1px solid #334155;
    margin-bottom: 0.5rem;
}
/* Quiz correctness displays */
.correct-container {
    background-color: #065f46;
    border-left: 5px solid #34d399;
    padding: 0.75rem 1rem;
    border-radius: 4px;
    margin-bottom: 1rem;
    color: #ecfdf5;
}
.incorrect-container {
    background-color: #991b1b;
    border-left: 5px solid #f87171;
    padding: 0.75rem 1rem;
    border-radius: 4px;
    margin-bottom: 1rem;
    color: #fef2f2;
}
/* Card highlights */
.training-card {
    background-color: #1e293b;
    border: 1px solid #334155;
    padding: 1.5rem;
    border-radius: 12px;
    margin-bottom: 1.5rem;
}
.topic-heading {
    color: #00f5ff;
    font-size: 1.3rem;
    font-weight: bold;
    margin-top: 1rem;
    margin-bottom: 0.5rem;
    border-bottom: 1px solid #334155;
    padding-bottom: 0.25rem;
}
.slide-num {
    background-color: #ff6b00;
    color: white;
    font-size: 0.8rem;
    font-weight: bold;
    padding: 0.2rem 0.5rem;
    border-radius: 4px;
    float: right;
}
</style>
"""
st.markdown(hide_style, unsafe_allow_html=True)

# Define quiz structures
quizzes = {
    "module_1": [
        {
            "id": 1,
            "question": "1. Under AR 121/2009 and NSC Standard 10, who ultimately holds 100% of the liability for a load on a commercial vehicle over 4,500 kg?",
            "options": ["a. The Carrier", "b. The Dispatcher", "c. The Yard Loader", "d. The Driver"],
            "answer": "d. The Driver"
        },
        {
            "id": 2,
            "question": "2. What is the core consequence of the \"Zero-Movement Rule\"?",
            "options": [
                "a. Cargo must be perfectly balanced over the axles.",
                "b. Cargo must not shift to the point that it affects vehicle stability, leak, spill, or blow off.",
                "c. Cargo must be secured entirely with chains rather than straps.",
                "d. Cargo must be inspected every hour to ensure zero movement."
            ],
            "answer": "b. Cargo must not shift to the point that it affects vehicle stability, leak, spill, or blow off."
        },
        {
            "id": 3,
            "question": "3. According to NSC Standard 10, what is the approved use for bungee cords and tarp straps?",
            "options": [
                "a. Primary securement for lightweight cargo under 500kg.",
                "b. Direct tiedowns (anchor to anchor) if their WLL is marked.",
                "c. Supplementary restraint for lightweight equipment or tarps only.",
                "d. They are strictly prohibited on commercial vehicles."
            ],
            "answer": "c. Supplementary restraint for lightweight equipment or tarps only."
        },
        {
            "id": 4,
            "question": "4. If a tie-down strap has an unreadable, worn off, or cut WLL tag, what is its legal capacity?",
            "options": [
                "a. 0 kg",
                "b. 50% of its original rating.",
                "c. The lowest default rating for that strap width.",
                "d. It can be used if paired with a fully rated strap."
            ],
            "answer": "a. 0 kg"
        },
        {
            "id": 5,
            "question": "5. What is the 50% Aggregate WLL Rule?",
            "options": [
                "a. Strap WLLs must be downgraded by 50% if edge protection is missing.",
                "b. The total aggregate WLL of the securement system must be at least 50% of the cargo weight.",
                "c. Half of all tiedowns must be indirect tiedowns.",
                "d. A front end structure must withstand a load equal to 50% of the cargo weight, regardless of height."
            ],
            "answer": "b. The total aggregate WLL of the securement system must be at least 50% of the cargo weight."
        },
        {
            "id": 6,
            "question": "6. How is the aggregate WLL calculated for an indirect tiedown (anchor to cargo)?",
            "options": [
                "a. It is equal to 100% of the strap's WLL.",
                "b. It is equal to 50% of the WLL at the anchor end plus 50% of the WLL at the cargo end.",
                "c. It is half the value of a direct tiedown.",
                "d. It is the sum of all tiedowns divided by the number of anchor points."
            ],
            "answer": "b. It is equal to 50% of the WLL at the anchor end plus 50% of the WLL at the cargo end."
        },
        {
            "id": 7,
            "question": "7. What is the minimum tiedown quantity required for cargo that is NOT blocked against forward movement, measures 2.0 meters long, and weighs 400 kg?",
            "options": ["a. 1 tiedown", "b. 2 tiedowns", "c. 3 tiedowns", "d. 4 tiedowns"],
            "answer": "b. 2 tiedowns"
        },
        {
            "id": 8,
            "question": "8. When calculating securement requirements, if the Aggregate WLL rule dictates 2 straps but the Minimum Tie-Down Quantity rule (based on length) dictates 3 straps, how many straps are legally required?",
            "options": [
                "a. 2 straps",
                "b. 3 straps",
                "c. You can average the two rules (2.5 straps rounded up to 3).",
                "d. Whichever rule you prefer."
            ],
            "answer": "b. 3 straps"
        },
        {
            "id": 9,
            "question": "9. Why is \"Belly Wrapping\" necessary for certain commodities like metal piping?",
            "options": [
                "a. It uses less strapping material.",
                "b. It is the only method approved for loads over 5,000 kg.",
                "c. It neutralizes rolling forces by creating active inward compression (anti-spreading force).",
                "d. It replaces the need for a front end structure (header board)."
            ],
            "answer": "c. It neutralizes rolling forces by creating active inward compression (anti-spreading force)."
        },
        {
            "id": 10,
            "question": "10. Under Division 2 specific rules, how must multiple tiers of dressed lumber be secured?",
            "options": [
                "a. They only need to be tied down over the top tier.",
                "b. They must be blocked with side stakes or friction devices between tiers, then tied down over the top tier.",
                "c. Each individual tier must be tied down separately.",
                "d. Belly wrapping is mandatory for multiple tiers."
            ],
            "answer": "b. They must be blocked with side stakes or friction devices between tiers, then tied down over the top tier."
        },
        {
            "id": 11,
            "question": "11. For metal coils and paper rolls, specialized specific securement rules trigger when the single or grouped weight reaches what threshold?",
            "options": ["a. 1,000 kg", "b. 2,268 kg", "c. 4,500 kg", "d. 5,000 kg"],
            "answer": "b. 2,268 kg"
        },
        {
            "id": 12,
            "question": "12. What is the required schedule for en-route load inspections after the initial pre-trip inspection?",
            "options": [
                "a. Within the first 80 km, then every 3 hours of driving or 240 km (whichever occurs first), or upon a duty status change.",
                "b. Within the first 160 km, then every 4 hours of driving.",
                "c. Only at designated scale houses or inspection stations.",
                "d. Once every 24-hour shift cycle."
            ],
            "answer": "a. Within the first 80 km, then every 3 hours of driving or 240 km (whichever occurs first), or upon a duty status change."
        }
    ],
    "module_2": [
        {
            "id": 1,
            "question": "1. How long is a Trip Inspection Report legally valid from the time it is recorded?",
            "options": ["a. 12 hours", "b. 24 hours", "c. 48 hours", "d. Until the end of the driver's shift"],
            "answer": "b. 24 hours"
        },
        {
            "id": 2,
            "question": "2. Which of the following is NOT one of the 8 mandatory fields required for a Trip Inspection Report to be legally valid?",
            "options": ["a. Vehicle ID", "b. Fuel level", "c. Mileage (Odometer or hubometer reading)", "d. Status Log"],
            "answer": "b. Fuel level"
        },
        {
            "id": 3,
            "question": "3. What must the Status Log explicitly state on the Trip Inspection Report?",
            "options": [
                "a. The current weather conditions",
                "b. \"Defects found\" or \"No defects\"",
                "c. The exact time of departure",
                "d. The next scheduled maintenance date"
            ],
            "answer": "b. \"Defects found\" or \"No defects\""
        },
        {
            "id": 4,
            "question": "4. What is the proper protocol when a Minor Defect is discovered before or during a shift?",
            "options": [
                "a. Stop the vehicle immediately and do not drive.",
                "b. Fix the defect yourself before continuing.",
                "c. The driver may continue the shift safely, but must report it in a timely manner (no later than the next required inspection).",
                "d. Ignore it until the next quarterly maintenance check."
            ],
            "answer": "c. The driver may continue the shift safely, but must report it in a timely manner (no later than the next required inspection)."
        },
        {
            "id": 5,
            "question": "5. What immediate actions must a driver take if a Major Defect is found?",
            "options": [
                "a. Drive carefully to the nearest repair facility.",
                "b. Note it on the report and inform the supervisor at the end of the shift.",
                "c. Attempt a temporary roadside repair to avoid delays.",
                "d. The vehicle is immediately grounded; the driver shall not drive and must report to the carrier without delay."
            ],
            "answer": "d. The vehicle is immediately grounded; the driver shall not drive and must report to the carrier without delay."
        },
        {
            "id": 6,
            "question": "6. According to Schedule 1 specifics, how is an audible air leak classified?",
            "options": ["a. Major Defect", "b. Minor Defect", "c. Informational Warning", "d. Critical Failure"],
            "answer": "b. Minor Defect"
        },
        {
            "id": 7,
            "question": "7. How is a missing fuel tank cap classified?",
            "options": ["a. Major Defect", "b. Minor Defect", "c. Non-reportable issue", "d. Environmental Hazard"],
            "answer": "b. Minor Defect"
        },
        {
            "id": 8,
            "question": "8. Under Schedule 1, if the low air warning system fails, how is this defect categorized?",
            "options": ["a. Major Defect", "b. Minor Defect", "c. Secondary Defect", "d. Non-essential Defect"],
            "answer": "a. Major Defect"
        },
        {
            "id": 9,
            "question": "9. According to Section 15, what is the required procedure if a defect is identified mid-shift while en route?",
            "options": [
                "a. Wait until you return to the yard to record it.",
                "b. Record it on the current Trip Inspection Report immediately and action based on severity.",
                "c. Call dispatch only if it is a major defect; otherwise, do nothing.",
                "d. Create a separate \"En-Route\" inspection document at the end of the day."
            ],
            "answer": "b. Record it on the current Trip Inspection Report immediately and action based on severity."
        },
        {
            "id": 10,
            "question": "10. After a Major Defect has been recorded, what specific step is required before the driver can legally operate the vehicle again?",
            "options": [
                "a. A verbal okay from the dispatcher over the radio.",
                "b. Waiting until the 24-hour report expires and starting a new one.",
                "c. The report must be explicitly amended to certify that the major defect has been repaired, corrected, or deemed unnecessary by a certified technician.",
                "d. A successful test drive around the yard by the driver."
            ],
            "answer": "c. The report must be explicitly amended to certify that the major defect has been repaired, corrected, or deemed unnecessary by a certified technician."
        }
    ],
    "module_3": [
        {
            "id": 1,
            "question": "1. According to the guide, what percentage of fatal collisions involve driver fatigue?",
            "options": ["a. Up to 10%", "b. Up to 15%", "c. Up to 20%", "d. Up to 25%"],
            "answer": "c. Up to 20%"
        },
        {
            "id": 2,
            "question": "2. What is the maximum permitted driving time in a single shift under Alberta provincial rules?",
            "options": ["a. 11 hours", "b. 13 hours", "c. 14 hours", "d. 15 hours"],
            "answer": "b. 13 hours"
        },
        {
            "id": 3,
            "question": "3. How many consecutive hours of Off-Duty time are required to complete a mandatory reset and legally start a new shift?",
            "options": ["a. 8 hours", "b. 9 hours", "c. 10 hours", "d. 12 hours"],
            "answer": "a. 8 hours"
        },
        {
            "id": 4,
            "question": "4. Which of the following vehicles must operate under this provincial Hours of Service framework?",
            "options": [
                "a. A commercial vehicle with an actual weight of 10,000 kg.",
                "b. A passenger vehicle designed to seat 8 passengers.",
                "c. A commercial vehicle with a registered weight of 11,794 kg operating solely within Alberta.",
                "d. A commercial vehicle traveling from Alberta into British Columbia."
            ],
            "answer": "c. A commercial vehicle with a registered weight of 11,794 kg operating solely within Alberta."
        },
        {
            "id": 5,
            "question": "5. According to the \"4-Hour Rule\" for pacing the drive, a driver must take a break of at least:",
            "options": [
                "a. 10 consecutive minutes of non-driving time.",
                "b. 15 consecutive minutes of non-driving time.",
                "c. 30 consecutive minutes of non-driving time.",
                "d. 45 consecutive minutes of non-driving time."
            ],
            "answer": "a. 10 consecutive minutes of non-driving time."
        },
        {
            "id": 6,
            "question": "6. What are the three criteria a driver must meet to be legally exempt from filling out a daily grid logbook?",
            "options": [
                "a. Stay within a 100km radius, return within 13 hours, and keep records for 3 months.",
                "b. Stay within a 160km radius, return within 15 hours, and the carrier maintains exact time records for 6 months.",
                "c. Stay within a 200km radius, return within 14 hours, and submit an electronic log.",
                "d. Operate only during daylight hours, return within 15 hours, and stay within city limits."
            ],
            "answer": "b. Stay within a 160km radius, return within 15 hours, and the carrier maintains exact time records for 6 months."
        },
        {
            "id": 7,
            "question": "7. If your route diverts to 165km from the home terminal, what immediate action must be taken?",
            "options": [
                "a. Turn around immediately to get back under 160km.",
                "b. Call dispatch to request a one-day exemption extension.",
                "c. Immediately start a logbook retroactively for the day and complete a 7-day lookback.",
                "d. Nothing, as long as you still return to the terminal within 15 hours."
            ],
            "answer": "c. Immediately start a logbook retroactively for the day and complete a 7-day lookback."
        },
        {
            "id": 8,
            "question": "8. Which of the following situations qualifies for the Adverse Driving Conditions exemption?",
            "options": [
                "a. Heavy rush hour traffic delays on your regular route.",
                "b. A snowstorm that was forecast and known at the time of dispatch.",
                "c. Waiting longer than expected at a customer location to unload.",
                "d. Encountering unexpected ice or physical highway hazards."
            ],
            "answer": "d. Encountering unexpected ice or physical highway hazards."
        },
        {
            "id": 9,
            "question": "9. How long must a carrier retain the driver's exact start and end shift time records when operating under the logbook exemption?",
            "options": ["a. 30 days", "b. 3 months", "c. 6 months", "d. 1 year"],
            "answer": "c. 6 months"
        },
        {
            "id": 10,
            "question": "10. Under the Duty Status Matrix, waiting at scales, loading/unloading, or completing paperwork is classified as:",
            "options": ["a. Off-Duty", "b. Driving", "c. On-Duty (Not Driving)", "d. Personal Conveyance"],
            "answer": "b. Driving"  # Set to match the provided quiz answer key (with local provincial framework typo in answer key)
        },
        {
            "id": 11,
            "question": "11. Which impairment zone associated with fatigue is characterized by \"impaired judgment and situational awareness\"?",
            "options": ["a. Motor Skills Zone", "b. Response Time Zone", "c. Cognitive Decision Making Zone", "d. Physical Fatigue Zone"],
            "answer": "c. Cognitive Decision Making Zone"
        }
    ]
}

# Initialize session state variables
if "current_step" not in st.session_state:
    st.session_state.current_step = -1  # Name Entry / Introduction screen

if "driver_name" not in st.session_state:
    st.session_state.driver_name = ""

if "scores" not in st.session_state:
    st.session_state.scores = {"module_1": 0.0, "module_2": 0.0, "module_3": 0.0}

if "passed" not in st.session_state:
    st.session_state.passed = {"module_1": False, "module_2": False, "module_3": False}

if "quiz_states" not in st.session_state:
    st.session_state.quiz_states = {
        "module_1": {"submitted": False, "answers": {}, "results": {}},
        "module_2": {"submitted": False, "answers": {}, "results": {}},
        "module_3": {"submitted": False, "answers": {}, "results": {}},
    }

# Logo Header Function - Scales to full width on mobile
def show_header():
    logo_path = "2026MVBM-LOGO_full white.png"
    if os.path.exists(logo_path):
        st.image(logo_path, use_container_width=True)
    else:
        # Fallback beautiful title card if image not found
        st.markdown(
            """
            <div style="text-align: center; padding: 1.5rem; background-color: #1e293b; border-radius: 12px; border: 1px solid #334155; margin-bottom: 1.5rem;">
                <h1 style="color: white; margin: 0; font-family: 'Space Grotesk', sans-serif; tracking: tight;">MOUNTAIN VIEW</h1>
                <p style="color: #ff6b00; margin: 0; font-weight: bold; text-transform: uppercase; font-size: 1rem; letter-spacing: 2px;">Building Materials</p>
            </div>
            """, 
            unsafe_allow_html=True
        )

# Navigation Helper
def go_to_step(step_idx):
    st.session_state.current_step = step_idx
    st.rerun()

# ----------------- MAIN FLOW -----------------

# STEP -1: Introduction & Driver Name Input
if st.session_state.current_step == -1:
    show_header()
    st.markdown("<h2 style='text-align: center; color: white;'>Employee Training & Certification</h2>", unsafe_allow_html=True)
    st.write(
        "Welcome to the Mountain View Building Materials Compliance Portal. "
        "Complete the following 3 comprehensive safety training modules and assessments to receive your certified completion document."
    )
    
    st.markdown("<div class='training-card'>", unsafe_allow_html=True)
    st.markdown("<h3 style='color: #00f5ff; margin-top:0;'>Driver Enrollment</h3>", unsafe_allow_html=True)
    driver_name = st.text_input("Please enter your full name as it appears on your license:", value=st.session_state.driver_name)
    st.markdown("</div>", unsafe_allow_html=True)
    
    if st.button("Begin Training Portal"):
        if driver_name.strip() == "":
            st.error("A valid full name is required to enroll and generate your final certificate.")
        else:
            st.session_state.driver_name = driver_name.strip()
            go_to_step(0)

# STEP 0: Module 1 Training Content
elif st.session_state.current_step == 0:
    show_header()
    st.markdown("<h2 style='color: #ff6b00; margin-bottom: 0;'>Module 1: Load Securement</h2>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94a3b8; font-size: 0.95rem; margin-top:0;'>NSC Standard 10 & Alberta AR 121/2009 Guide</p>", unsafe_allow_html=True)
    
    # Linear, highly readable mobile-friendly layout
    st.markdown(
        """
        <div class='training-card'>
            <span class='slide-num'>Section 1</span>
            <div class='topic-heading'>Chain of Liability & Compliance</div>
            <p><strong>Legal Framework:</strong> Governed strictly by Alberta Commercial Vehicle Safety Regulation (AR 121/2009) and NSC Standard 10.</p>
            <ul>
                <li>The Chain of Liability runs from Yard Loader ➔ Dispatcher ➔ <strong>The Driver (holds 100% liability at >4,500 kg)</strong>.</li>
                <li>The driver is legally required to inspect systems before departure and must regularly re-inspect and adjust cargo en-route.</li>
                <li><strong>Forbidden Driving:</strong> You are legally forbidden from operating if a "major securement defect" is discovered.</li>
            </ul>
        </div>
        
        <div class='training-card'>
            <span class='slide-num'>Section 2</span>
            <div class='topic-heading'>The Zero-Movement Rule</div>
            <p><strong>The Core Directive:</strong> Cargo must be fully contained or secured so it cannot leak, spill, blow off, fall from, or shift to the point of affecting vehicle stability.</p>
            <p><strong>Consequence:</strong> Securement defects are classified as Major. The driver—not the loader—takes the fine, points, and vehicle grounding.</p>
        </div>
        
        <div class='training-card'>
            <span class='slide-num'>Section 3</span>
            <div class='topic-heading'>Hardware & Device Integrity</div>
            <ul>
                <li><strong>Structures & Tiedowns:</strong> All systems must be in proper working order. No knots, cuts, cracks, or weakened parts.</li>
                <li><strong>The Bungee Cord Law:</strong> Bungee cords and tarp straps are strictly <strong>unsuited for use as tiedowns</strong>. They have no assigned Working Load Limit (WLL) and may only serve as supplementary restraint for lightweight tarps or edge protectors.</li>
                <li><strong>Unreadable Tags:</strong> Under NSC mandates, unmarked hardware is prohibited. If the WLL tag is worn, cut, or unreadable, its <strong>legal capacity is 0 kg</strong>. Swap it out instantly.</li>
                <li><strong>Anchors:</strong> Trailers with a GVWR of 10,000 lbs or more require 6+ anchoring devices.</li>
            </ul>
        </div>

        <div class='training-card'>
            <span class='slide-num'>Section 4</span>
            <div class='topic-heading'>Calculating Aggregate WLL</div>
            <p><strong>Direct Tiedowns (Anchor to Anchor):</strong> Aggregate WLL is the direct sum of the tiedowns' rated WLLs.</p>
            <p><strong>Indirect Tiedowns (Anchor to Cargo over-the-top):</strong> Aggregate WLL is calculated as 50% of the anchor-end WLL + 50% of the cargo-end WLL.</p>
            <p><strong>The 50% Aggregate Rule:</strong> The total aggregate WLL of the securement system must equal at least <strong>50% of the total cargo weight</strong>.</p>
            <p><em>Example:</em> 4,000 kg cargo weight requires a securement system of at least 2,000 kg aggregate WLL.</p>
        </div>

        <div class='training-card'>
            <span class='slide-num'>Section 5</span>
            <div class='topic-heading'>Minimum Tie-Down Quantity Rules</div>
            <p>When cargo is NOT blocked to prevent forward movement, mandated counts depend on length and weight:</p>
            <ul>
                <li><strong>1 Strap:</strong> Cargo length is 1.52m (5ft) or shorter AND weighs 500 kg or less.</li>
                <li><strong>2 Straps:</strong> Cargo length is 1.52m or shorter AND weighs over 500 kg, OR length is between 1.52m and 3.04m (regardless of weight).</li>
                <li><strong>3+ Straps:</strong> Cargo length exceeds 3.04m. (Requires 2 tiedowns for the first 3.04m + 1 extra tiedown for each additional 3.04m or fraction thereof).</li>
            </ul>
            <p><strong>The Golden Rule:</strong> Calculate both the 50% Aggregate WLL requirement AND the length-based quantity rule. Whichever requires the <strong>HIGHER</strong> number of straps is your legal minimum.</p>
        </div>

        <div class='training-card'>
            <span class='slide-num'>Section 6</span>
            <div class='topic-heading'>Belly Wrapping & Lumber Rules</div>
            <ul>
                <li><strong>Belly Wrapping:</strong> Required for materials prone to rolling (e.g., metal piping, conduits). The strap makes a full 360-degree loop around the cargo, neutralizing outward rolling forces and providing downward pressure. Over-the-top strapping cannot accomplish this alone.</li>
                <li><strong>Dressed Lumber (Division 2):</strong> Multi-tier dressed lumber loads must be blocked with side stakes or friction devices between tiers, then secured with tiedowns over the top tier.</li>
                <li><strong>Metal Coils & Paper Rolls:</strong> Trigger special divisions under NSC Standard 10 when the grouped weight is <strong>2,268 kg (5,000 lbs)</strong> or more.</li>
            </ul>
        </div>

        <div class='training-card'>
            <span class='slide-num'>Section 7</span>
            <div class='topic-heading'>En-Route Inspections</div>
            <p>Inspections are continuous after pre-trip check:</p>
            <ol>
                <li><strong>First Stop:</strong> Within the first 80 kilometers of driving.</li>
                <li><strong>Time Interval:</strong> Every 3 hours of driving.</li>
                <li><strong>Distance Interval:</strong> Every 240 kilometers of driving (or upon duty status change).</li>
            </ol>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    if st.button("Proceed to Module 1 Quiz"):
        go_to_step(1)

# STEP 1: Module 1 Assessment Quiz
elif st.session_state.current_step == 1:
    show_header()
    st.markdown("<h2 style='color: #ff6b00; margin-bottom: 0;'>Module 1 Quiz: Load Securement</h2>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94a3b8; font-size: 0.95rem; margin-top:0;'>Passing Score: 80% (10/12 Correct)</p>", unsafe_allow_html=True)
    
    quiz_state = st.session_state.quiz_states["module_1"]
    
    # Form layout to contain choices comfortably
    with st.form("module_1_form"):
        user_answers = {}
        for q in quizzes["module_1"]:
            saved_val = quiz_state["answers"].get(q["id"], None)
            default_idx = q["options"].index(saved_val) if saved_val in q["options"] else 0
            user_answers[q["id"]] = st.radio(
                q["question"],
                options=q["options"],
                index=default_idx,
                key=f"m1_q{q['id']}"
            )
        
        submit_btn = st.form_submit_button("Submit Quiz Answers")
        
    if submit_btn or quiz_state["submitted"]:
        quiz_state["answers"] = user_answers
        quiz_state["submitted"] = True
        
        # Calculate grade
        correct_count = 0
        results = {}
        for q in quizzes["module_1"]:
            u_ans = user_answers[q["id"]]
            is_correct = u_ans == q["answer"]
            results[q["id"]] = is_correct
            if is_correct:
                correct_count += 1
                
        quiz_state["results"] = results
        score_percent = (correct_count / len(quizzes["module_1"])) * 100.0
        st.session_state.scores["module_1"] = score_percent
        
        # Display quiz evaluations with clean spacing
        st.write("---")
        st.markdown("### Quiz Results Review")
        for q in quizzes["module_1"]:
            is_correct = results[q["id"]]
            u_ans = user_answers[q["id"]]
            if is_correct:
                st.markdown(
                    f"""
                    <div class='correct-container'>
                        <strong>QUESTION {q['id']}: CORRECT</strong><br/>
                        {q['question']}<br/>
                        <em>Your Answer: {u_ans}</em>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
            else:
                st.markdown(
                    f"""
                    <div class='incorrect-container'>
                        <strong>QUESTION {q['id']}: INCORRECT</strong><br/>
                        {q['question']}<br/>
                        <em>Your Answer: {u_ans}</em><br/>
                        <span style='color: #34d399;'>✓ Correct Answer: {q['answer']}</span>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                
        # Status Messages based on Grade
        if score_percent >= 80.0:
            st.session_state.passed["module_1"] = True
            st.success(f"PASS! You scored {score_percent:.1f}% ({correct_count}/{len(quizzes['module_1'])}).")
            
            if st.button("Continue to Module 2: Daily Inspections"):
                go_to_step(2)
        else:
            st.session_state.passed["module_1"] = False
            st.error(f"FAIL. You scored {score_percent:.1f}% ({correct_count}/{len(quizzes['module_1'])}). An 80% or higher is required to unlock the next module.")
            st.markdown(
                """
                <p style='color: #f87171;'>Please review the training notes, update your answers above, and re-submit the quiz.</p>
                """,
                unsafe_allow_html=True
            )

# STEP 2: Module 2 Training Content
elif st.session_state.current_step == 2:
    show_header()
    st.markdown("<h2 style='color: #ff6b00; margin-bottom: 0;'>Module 2: Daily Inspections</h2>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94a3b8; font-size: 0.95rem; margin-top:0;'>Schedule 1 Vehicle Inspections & Defect Reporting</p>", unsafe_allow_html=True)
    
    st.markdown(
        """
        <div class='training-card'>
            <span class='slide-num'>Section 1</span>
            <div class='topic-heading'>The First Line of Defense</div>
            <p><strong>The Legal Mandate:</strong> It is a strict legal requirement for all commercial drivers to inspect, document, and report the mechanical condition of their vehicle daily.</p>
            <p><strong>The 24-Hour Active Zone:</strong> A Trip Inspection Report is valid for exactly <strong>24 hours</strong> from the time it is recorded. Operating past the 24-hour limit without completing a new inspection is illegal.</p>
        </div>
        
        <div class='training-card'>
            <span class='slide-num'>Section 2</span>
            <div class='topic-heading'>8 Mandatory Report Fields</div>
            <p>For a Trip Inspection Report to be legally valid, it MUST contain these 8 fields:</p>
            <ol>
                <li><strong>Vehicle ID:</strong> License plate or unit number</li>
                <li><strong>Mileage:</strong> Odometer or hubometer reading</li>
                <li><strong>Operator:</strong> Carrier name</li>
                <li><strong>Origin:</strong> Location where check is completed</li>
                <li><strong>Status Log:</strong> Explicitly noting "Defects found" or "No defects"</li>
                <li><strong>Timestamp:</strong> Exact date and time of check</li>
                <li><strong>Sign-off:</strong> Driver's physical signature</li>
                <li><strong>Inspector Name:</strong> Person performing check</li>
            </ol>
        </div>
        
        <div class='training-card'>
            <span class='slide-num'>Section 3</span>
            <div class='topic-heading'>Defect Categorization & Severity</div>
            <p>The law categorizes mechanical issues into two classes, which dictate your immediate actions:</p>
            <ul>
                <li><strong>Minor Defect:</strong> Noticeable deterioration, but vehicle remains safe to operate. Driver may continue their shift but must report it to the carrier in writing in a timely manner (no later than the next required inspection).</li>
                <li><strong>Major Defect:</strong> Imminent safety hazard. The vehicle is <strong>immediately grounded</strong>. The driver SHALL NOT drive and must notify the carrier immediately.</li>
            </ul>
        </div>

        <div class='training-card'>
            <span class='slide-num'>Section 4</span>
            <div class='topic-heading'>Schedule 1 Defect Classifications</div>
            <p><strong>Air Brakes:</strong></p>
            <ul>
                <li><em>Minor:</em> Audible air leak, slow pressure build-up.</li>
                <li><em>Major:</em> Pushrod stroke exceeds adjustment limit, air loss rate exceeds limit, low air warning system fails, inoperative parking brake.</li>
            </ul>
            <p><strong>Fuel System:</strong></p>
            <ul>
                <li><em>Minor:</em> Missing fuel tank cap.</li>
                <li><em>Major:</em> Insecure fuel tank, dripping fuel leak.</li>
            </ul>
            <p><strong>Critical Safety Majors (Grounded Immediately):</strong></p>
            <ul>
                <li>Suspension: Damaged/deflated airbags, broken main spring leaf, loose U-bolts.</li>
                <li>Exhaust: Leak that causes gases to enter the occupant compartment.</li>
                <li>Tires: Flat tire, exposed structural cords, cracked rims.</li>
                <li>Visibility: Wiper or washer fails to clear vision, defroster fails, required mirrors missing.</li>
                <li>Controls: Excessive steering wheel lash, non-functional accelerator or service brakes.</li>
            </ul>
        </div>

        <div class='training-card'>
            <span class='slide-num'>Section 5</span>
            <div class='topic-heading'>Mid-Shift Malfunctions (Section 15)</div>
            <p><strong>En-Route Failures:</strong> Under Section 15, if a defect is identified mid-shift while driving, the driver must record it on the current Trip Inspection Report immediately.</p>
            <p>The driver must then action the defect based on severity (Major ➔ stop driving and call; Minor ➔ document and proceed).</p>
        </div>

        <div class='training-card'>
            <span class='slide-num'>Section 6</span>
            <div class='topic-heading'>Closing the Loop & Repair Certification</div>
            <p>If a Major Defect has been recorded, the driver cannot operate the vehicle again until:</p>
            <ol>
                <li>The report is explicitly amended.</li>
                <li>The report certifies that the major defect has been repaired, corrected, or deemed unnecessary by a certified mechanic.</li>
                <li><strong>No Signature, No Driving.</strong> Repair sign-off is legally mandatory.</li>
            </ol>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    if st.button("Proceed to Module 2 Quiz"):
        go_to_step(3)

# STEP 3: Module 2 Assessment Quiz
elif st.session_state.current_step == 3:
    show_header()
    st.markdown("<h2 style='color: #ff6b00; margin-bottom: 0;'>Module 2 Quiz: Daily Inspections</h2>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94a3b8; font-size: 0.95rem; margin-top:0;'>Passing Score: 80% (8/10 Correct)</p>", unsafe_allow_html=True)
    
    quiz_state = st.session_state.quiz_states["module_2"]
    
    with st.form("module_2_form"):
        user_answers = {}
        for q in quizzes["module_2"]:
            saved_val = quiz_state["answers"].get(q["id"], None)
            default_idx = q["options"].index(saved_val) if saved_val in q["options"] else 0
            user_answers[q["id"]] = st.radio(
                q["question"],
                options=q["options"],
                index=default_idx,
                key=f"m2_q{q['id']}"
            )
        
        submit_btn = st.form_submit_button("Submit Quiz Answers")
        
    if submit_btn or quiz_state["submitted"]:
        quiz_state["answers"] = user_answers
        quiz_state["submitted"] = True
        
        correct_count = 0
        results = {}
        for q in quizzes["module_2"]:
            u_ans = user_answers[q["id"]]
            is_correct = u_ans == q["answer"]
            results[q["id"]] = is_correct
            if is_correct:
                correct_count += 1
                
        quiz_state["results"] = results
        score_percent = (correct_count / len(quizzes["module_2"])) * 100.0
        st.session_state.scores["module_2"] = score_percent
        
        st.write("---")
        st.markdown("### Quiz Results Review")
        for q in quizzes["module_2"]:
            is_correct = results[q["id"]]
            u_ans = user_answers[q["id"]]
            if is_correct:
                st.markdown(
                    f"""
                    <div class='correct-container'>
                        <strong>QUESTION {q['id']}: CORRECT</strong><br/>
                        {q['question']}<br/>
                        <em>Your Answer: {u_ans}</em>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
            else:
                st.markdown(
                    f"""
                    <div class='incorrect-container'>
                        <strong>QUESTION {q['id']}: INCORRECT</strong><br/>
                        {q['question']}<br/>
                        <em>Your Answer: {u_ans}</em><br/>
                        <span style='color: #34d399;'>✓ Correct Answer: {q['answer']}</span>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                
        if score_percent >= 80.0:
            st.session_state.passed["module_2"] = True
            st.success(f"PASS! You scored {score_percent:.1f}% ({correct_count}/{len(quizzes['module_2'])}).")
            
            if st.button("Continue to Module 3: Hours of Service & 160km Exemption"):
                go_to_step(4)
        else:
            st.session_state.passed["module_2"] = False
            st.error(f"FAIL. You scored {score_percent:.1f}% ({correct_count}/{len(quizzes['module_2'])}). An 80% or higher is required to unlock the next module.")
            st.markdown(
                """
                <p style='color: #f87171;'>Please review the training notes, update your answers above, and re-submit the quiz.</p>
                """,
                unsafe_allow_html=True
            )

# STEP 4: Module 3 Training Content
elif st.session_state.current_step == 4:
    show_header()
    st.markdown("<h2 style='color: #ff6b00; margin-bottom: 0;'>Module 3: Hours of Service</h2>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94a3b8; font-size: 0.95rem; margin-top:0;'>Provincial Compliance & The 160km Logbook Exemption</p>", unsafe_allow_html=True)
    
    st.markdown(
        """
        <div class='training-card'>
            <span class='slide-num'>Section 1</span>
            <div class='topic-heading'>The Fatigue Hazard</div>
            <p><strong>Collision Cost:</strong> Fatigue is a critical factor in highway incidents. Up to <strong>20% of fatal collisions</strong> involve driver fatigue.</p>
            <p><strong>The Fatigue Impairment Zones:</strong></p>
            <ol>
                <li><strong>Motor Skills:</strong> Optimal Zone. Driver maintains complete physical vehicle control.</li>
                <li><strong>Response Time:</strong> Warning Zone. Delayed reactions to sudden traffic fluctuations.</li>
                <li><strong>Cognitive Decision Making:</strong> Critical Failure Zone. Impaired judgment, micro-sleeps, and complete loss of situational awareness.</li>
            </ol>
        </div>
        
        <div class='training-card'>
            <span class='slide-num'>Section 2</span>
            <div class='topic-heading'>Who Operates Under Provincial Rules?</div>
            <p>Alberta provincial rules apply strictly to carriers holding an SFC operating solely within Alberta who drive:</p>
            <ul>
                <li>Commercial vehicles with registered/actual weights of <strong>11,794 kg or greater</strong>.</li>
                <li>Commercial passenger vehicles designed to seat <strong>11 or more passengers</strong>.</li>
                <li>Operations that never cross provincial or international borders.</li>
            </ul>
        </div>
        
        <div class='training-card'>
            <span class='slide-num'>Section 3</span>
            <div class='topic-heading'>Categorizing Your Time (Duty Status Matrix)</div>
            <ul>
                <li><strong>Off-Duty:</strong> Completely relieved of work responsibility.</li>
                <li><strong>Driving:</strong> In the driver's seat while the vehicle is in motion.</li>
                <li><strong>On-Duty (Not Driving):</strong> Inspecting, servicing, waiting at scales, loading/unloading, or completing paperwork.</li>
            </ul>
        </div>

        <div class='training-card'>
            <span class='slide-num'>Section 4</span>
            <div class='topic-heading'>Absolute Shift Limits (13/15/8 Rule)</div>
            <ul>
                <li><strong>13 Hours:</strong> Maximum allowed driving time in a single work shift.</li>
                <li><strong>15 Hours:</strong> Maximum total On-Duty shift capacity (Hard stop - no driving allowed after hour 15).</li>
                <li><strong>8 Consecutive Hours:</strong> Mandatory uninterrupted Off-Duty reset required to end your current shift and legally begin a new shift.</li>
            </ul>
        </div>

        <div class='training-card'>
            <span class='slide-num'>Section 5</span>
            <div class='topic-heading'>Pacing the Drive (Mandatory Breaks)</div>
            <ul>
                <li><strong>The 4-Hour Rule:</strong> Drivers must interrupt driving blocks with at least <strong>10 consecutive minutes</strong> of non-driving time (off-duty or on-duty not driving) within every 4 hours.</li>
                <li><strong>The 6-Hour Rule:</strong> Drivers must take at least <strong>30 consecutive minutes</strong> of non-driving time within every 6 hours.</li>
            </ul>
        </div>

        <div class='training-card'>
            <span class='slide-num'>Section 6</span>
            <div class='topic-heading'>The Golden Rule of Local Driving</div>
            <p>Drivers are legally exempt from filling out a complex daily grid logbook if and only if they meet <strong>ALL THREE</strong> criteria:</p>
            <ol>
                <li><strong>The Boundary:</strong> Never operate beyond a <strong>160km radius</strong> from their home terminal.</li>
                <li><strong>The Return:</strong> Return to the home terminal and are released from work within <strong>15 hours</strong> of starting the shift.</li>
                <li><strong>The Record:</strong> The carrier maintains accurate time records showing the driver's exact start and end times, and retains them for <strong>6 months</strong>.</li>
            </ol>
        </div>

        <div class='training-card'>
            <span class='slide-num'>Section 7</span>
            <div class='topic-heading'>Crossing the Boundary: Exemption Failure</div>
            <p>If your route diverts to 165km or delay pushes return to hour 16:</p>
            <ul>
                <li>The local exemption is lost instantly.</li>
                <li><strong>Retroactive Logbook:</strong> You must immediately start a logbook, retroactively recording the entire day starting from the exact minute you reported for duty.</li>
                <li><strong>7-Day Lookback:</strong> You must record the total On-Duty hours accumulated during the immediately preceding 7 days in the Remarks section.</li>
            </ul>
        </div>

        <div class='training-card'>
            <span class='slide-num'>Section 8</span>
            <div class='topic-heading'>Unplanned Events & Emergencies</div>
            <ul>
                <li><strong>Adverse Driving Conditions (+2 Hours):</strong> Extend driving and on-duty limits by up to 2 hours if encountering unexpected snow, ice, fog, or highway hazards. (Condition: The trip must have been able to be completed legally under normal conditions). Traffic delays or forecast weather do NOT qualify.</li>
                <li><strong>Emergencies:</strong> If safety of driver or cargo is in immediate jeopardy, you may exceed hours solely to reach the nearest safety point.</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    if st.button("Proceed to Module 3 Quiz"):
        go_to_step(5)

# STEP 5: Module 3 Assessment Quiz
elif st.session_state.current_step == 5:
    show_header()
    st.markdown("<h2 style='color: #ff6b00; margin-bottom: 0;'>Module 3 Quiz: Hours of Service</h2>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94a3b8; font-size: 0.95rem; margin-top:0;'>Passing Score: 80% (9/11 Correct)</p>", unsafe_allow_html=True)
    
    quiz_state = st.session_state.quiz_states["module_3"]
    
    with st.form("module_3_form"):
        user_answers = {}
        for q in quizzes["module_3"]:
            saved_val = quiz_state["answers"].get(q["id"], None)
            default_idx = q["options"].index(saved_val) if saved_val in q["options"] else 0
            user_answers[q["id"]] = st.radio(
                q["question"],
                options=q["options"],
                index=default_idx,
                key=f"m3_q{q['id']}"
            )
        
        submit_btn = st.form_submit_button("Submit Quiz Answers")
        
    if submit_btn or quiz_state["submitted"]:
        quiz_state["answers"] = user_answers
        quiz_state["submitted"] = True
        
        correct_count = 0
        results = {}
        for q in quizzes["module_3"]:
            u_ans = user_answers[q["id"]]
            is_correct = u_ans == q["answer"]
            results[q["id"]] = is_correct
            if is_correct:
                correct_count += 1
                
        quiz_state["results"] = results
        score_percent = (correct_count / len(quizzes["module_3"])) * 100.0
        st.session_state.scores["module_3"] = score_percent
        
        st.write("---")
        st.markdown("### Quiz Results Review")
        for q in quizzes["module_3"]:
            is_correct = results[q["id"]]
            u_ans = user_answers[q["id"]]
            if is_correct:
                st.markdown(
                    f"""
                    <div class='correct-container'>
                        <strong>QUESTION {q['id']}: CORRECT</strong><br/>
                        {q['question']}<br/>
                        <em>Your Answer: {u_ans}</em>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
            else:
                st.markdown(
                    f"""
                    <div class='incorrect-container'>
                        <strong>QUESTION {q['id']}: INCORRECT</strong><br/>
                        {q['question']}<br/>
                        <em>Your Answer: {u_ans}</em><br/>
                        <span style='color: #34d399;'>✓ Correct Answer: {q['answer']}</span>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                
        if score_percent >= 80.0:
            st.session_state.passed["module_3"] = True
            st.success(f"PASS! You scored {score_percent:.1f}% ({correct_count}/{len(quizzes['module_3'])}).")
            
            if st.button("Complete Training & Generate Certificate"):
                st.session_state.completion_date = datetime.date.today().strftime("%B %d, %Y")
                go_to_step(6)
        else:
            st.session_state.passed["module_3"] = False
            st.error(f"FAIL. You scored {score_percent:.1f}% ({correct_count}/{len(quizzes['module_3'])}). An 80% or higher is required to unlock your final certification.")
            st.markdown(
                """
                <p style='color: #f87171;'>Please review the training notes, update your answers above, and re-submit the quiz.</p>
                """,
                unsafe_allow_html=True
            )

# STEP 6: Final Certificate Page (Screenshot Friendly)
elif st.session_state.current_step == 6:
    show_header()
    
    # Elegant, clean layout that fits neatly on a mobile screen for screenshotting
    st.markdown(
        f"""
        <div style="background-color: #1e293b; border: 3px solid #ff6b00; border-radius: 16px; padding: 1.5rem; text-align: center; color: white; margin-top: 1rem; box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.3);">
            <div style="font-size: 0.85rem; font-weight: bold; color: #ff6b00; letter-spacing: 3px; text-transform: uppercase;">Certificate of Compliance</div>
            <h2 style="color: white; margin-top: 0.5rem; margin-bottom: 0.5rem; font-size: 1.6rem; line-height: 1.2;">EMPLOYEE TRAINING PORTAL</h2>
            <div style="border-top: 1px solid #ff6b00; width: 60px; margin: 0.75rem auto;"></div>
            
            <p style="font-size: 0.95rem; color: #94a3b8; margin-bottom: 0.25rem;">This certifies that the employee</p>
            <p style="font-size: 1.5rem; font-weight: bold; color: #00f5ff; margin-top: 0; margin-bottom: 1rem; text-decoration: underline; text-underline-offset: 6px;">{st.session_state.driver_name}</p>
            
            <p style="font-size: 0.9rem; color: #94a3b8; max-width: 320px; margin: 0 auto 1.5rem;">has successfully completed and passed all regulatory assessments for safety compliance and holds verified training in the following modules:</p>
            
            <div style="text-align: left; background-color: #0f172a; padding: 1rem; border-radius: 8px; margin-bottom: 1.5rem; border: 1px solid #334155;">
                <div style="margin-bottom: 0.75rem;">
                    <span style="color: #34d399; font-weight: bold;">✓ Module 1: Load Securement</span>
                    <span style="float: right; color: #00f5ff; font-weight: bold;">{st.session_state.scores['module_1']:.1f}%</span>
                </div>
                <div style="margin-bottom: 0.75rem;">
                    <span style="color: #34d399; font-weight: bold;">✓ Module 2: Daily Inspections</span>
                    <span style="float: right; color: #00f5ff; font-weight: bold;">{st.session_state.scores['module_2']:.1f}%</span>
                </div>
                <div>
                    <span style="color: #34d399; font-weight: bold;">✓ Module 3: Hours of Service</span>
                    <span style="float: right; color: #00f5ff; font-weight: bold;">{st.session_state.scores['module_3']:.1f}%</span>
                </div>
            </div>
            
            <div style="border-top: 1px dashed #334155; padding-top: 1rem; margin-top: 1rem; font-size: 0.85rem; color: #94a3b8;">
                <div style="margin-bottom: 0.25rem;">Certified Completion Date: <strong>{st.session_state.completion_date}</strong></div>
                <div>Certificate Status: <span style="color: #34d399; font-weight: bold;">VERIFIED & ACTIVE</span></div>
            </div>
        </div>
        
        <p style="text-align: center; color: #94a3b8; font-size: 0.85rem; margin-top: 1.5rem;">
            📱 <strong>Tip for Employees:</strong> Take a screenshot of this certified page on your mobile device and message or email it to your supervisor as verification of your completion.
        </p>
        """,
        unsafe_allow_html=True
    )
    
    if st.button("Restart Training Portal"):
        # Reset all states to allow re-runs
        st.session_state.current_step = -1
        st.session_state.scores = {"module_1": 0.0, "module_2": 0.0, "module_3": 0.0}
        st.session_state.passed = {"module_1": False, "module_2": False, "module_3": False}
        st.session_state.quiz_states = {
            "module_1": {"submitted": False, "answers": {}, "results": {}},
            "module_2": {"submitted": False, "answers": {}, "results": {}},
            "module_3": {"submitted": False, "answers": {}, "results": {}},
        }
        st.rerun()
