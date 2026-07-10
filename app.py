# -*- coding: utf-8 -*-
"""
Mountain View Building Materials - Safety & Compliance Training Application
Designed by expert UI/UX and Streamlit developers.

To run this application locally:
1. Ensure Python 3.10+ is installed.
2. Install dependencies:
   pip install streamlit pillow
3. Run the application:
   streamlit run app.py
"""

import streamlit as st
import datetime
import base64
from PIL import Image
import os

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="MVBM Safety & Compliance Certification",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# --- CUSTOM CSS & BENTO SLATE STYLING ---
# We inject custom CSS to create the "Bento Slate" high-contrast slate-and-indigo theme
# and support responsive layouts, typography tracking, and the custom progress timeline.
bento_slate_css = """
<style>
    /* Global Background & Typography */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;900&family=JetBrains+Mono:wght@400;500&display=swap');
    
    html, body, [data-testid="stAppViewContainer"] {
        background-color: #f8fafc !important; /* Cool Slate Light Gray */
        color: #0f172a !important; /* Deep Slate Charcoal */
        font-family: 'Inter', sans-serif !important;
    }
    
    /* Hide Streamlit Default Elements for Corporate Whitelabel Feel */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    [data-testid="stHeader"] {background: rgba(0,0,0,0) !important;}
    
    /* Bento Grid Card Base Styling */
    .bento-card {
        background-color: #ffffff;
        border: 2px solid #e2e8f0; /* Sophisticated deep slate border */
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 20px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.02);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }
    .bento-card:hover {
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.08), 0 4px 6px -2px rgba(0, 0, 0, 0.04);
        border-color: #cbd5e1;
    }
    
    /* Specialized Dark Logo Card */
    .bento-logo-card {
        background-color: #0f172a !important; /* Rich Dark Slate for White Logo visibility */
        border: 2px solid #334155 !important;
        border-radius: 16px;
        padding: 30px;
        display: flex;
        flex-col: column;
        align-items: center;
        justify-content: center;
        text-align: center;
    }
    
    /* Color Badges & Accents */
    .accent-badge {
        background-color: #e0e7ff; /* Soft Indigo */
        color: #4f46e5; /* Active Indigo */
        font-size: 11px;
        font-weight: 600;
        letter-spacing: 0.05em;
        text-transform: uppercase;
        padding: 4px 10px;
        border-radius: 9999px;
        display: inline-block;
        margin-bottom: 12px;
    }
    .success-badge {
        background-color: #d1fae5; /* Soft Emerald */
        color: #059669; /* Passing/Success Emerald */
        font-size: 11px;
        font-weight: 600;
        letter-spacing: 0.05em;
        text-transform: uppercase;
        padding: 4px 10px;
        border-radius: 9999px;
        display: inline-block;
        margin-bottom: 12px;
    }
    .danger-badge {
        background-color: #fee2e2; /* Soft Red */
        color: #dc2626; /* Warning Red */
        font-size: 11px;
        font-weight: 600;
        letter-spacing: 0.05em;
        text-transform: uppercase;
        padding: 4px 10px;
        border-radius: 9999px;
        display: inline-block;
        margin-bottom: 12px;
    }
    
    /* Custom Timeline Elements */
    .timeline-container {
        display: flex;
        flex-direction: column;
        gap: 16px;
        margin-top: 15px;
    }
    .timeline-step {
        display: flex;
        align-items: center;
        gap: 16px;
        padding: 12px 16px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
        background-color: #f8fafc;
        transition: all 0.2s ease;
    }
    .timeline-step.active {
        background-color: #f5f3ff;
        border-color: #818cf8;
        box-shadow: 0 4px 12px rgba(99, 102, 241, 0.08);
    }
    .timeline-indicator {
        width: 32px;
        height: 32px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 700;
        font-size: 14px;
    }
    .timeline-indicator.incomplete {
        background-color: #e2e8f0;
        color: #64748b;
    }
    .timeline-indicator.active {
        background-color: #4f46e5;
        color: #ffffff;
        box-shadow: 0 0 10px rgba(79, 70, 229, 0.4);
    }
    .timeline-indicator.complete {
        background-color: #10b981;
        color: #ffffff;
    }
    
    /* Study Material Custom Warning Callouts */
    .bungee-card {
        border-left: 6px solid #ef4444 !important; /* Critical warning red */
        background-color: #fef2f2 !important;
        border-radius: 12px;
        padding: 20px;
        margin: 20px 0;
        border: 1px solid #fecaca;
    }
    .info-callout {
        border-left: 6px solid #3b82f6 !important;
        background-color: #eff6ff !important;
        border-radius: 12px;
        padding: 20px;
        margin: 20px 0;
        border: 1px solid #bfdbfe;
    }
    
    /* Large Headers with responsive tracking */
    .display-header {
        font-family: 'Inter', sans-serif;
        font-size: 32px;
        font-weight: 900;
        letter-spacing: -0.025em;
        line-height: 1.15;
        color: #0f172a;
        margin-bottom: 8px;
    }
    .section-subheader {
        font-family: 'Inter', sans-serif;
        font-size: 14px;
        font-weight: 500;
        letter-spacing: 0.1em;
        text-transform: uppercase;
        color: #64748b;
        margin-bottom: 24px;
    }
    
    /* Interactive Profile Badge */
    .profile-badge {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 12px;
        border-radius: 12px;
        background-color: #f1f5f9;
        border: 1px solid #e2e8f0;
        margin-bottom: 12px;
    }
    
    /* Official Certificate layout styling optimized for screenshot */
    .certificate-canvas {
        background-color: #ffffff;
        border: 10px double #475569;
        border-radius: 20px;
        padding: 40px;
        text-align: center;
        max-width: 800px;
        margin: 0 auto;
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
    }
    .cert-title {
        font-family: 'Inter', sans-serif;
        font-size: 36px;
        font-weight: 900;
        color: #0f172a;
        letter-spacing: 0.05em;
        text-transform: uppercase;
        margin-top: 20px;
        margin-bottom: 4px;
    }
    .cert-subtitle {
        font-size: 14px;
        color: #64748b;
        text-transform: uppercase;
        letter-spacing: 0.15em;
        font-weight: 600;
        margin-bottom: 30px;
    }
    .cert-recipient {
        font-size: 28px;
        font-weight: 800;
        color: #4f46e5;
        border-bottom: 2px solid #e2e8f0;
        display: inline-block;
        padding-bottom: 4px;
        min-width: 300px;
        margin-bottom: 20px;
    }
    
    /* Mono fonts for codes / logs */
    .font-mono-tag {
        font-family: 'JetBrains Mono', monospace;
        font-size: 12px;
        color: #475569;
    }
    
    /* Streamlit widgets customized */
    div.stButton > button {
        background-color: #4f46e5 !important;
        color: white !important;
        font-weight: 600 !important;
        border-radius: 8px !important;
        padding: 10px 24px !important;
        border: none !important;
        transition: all 0.2s ease !important;
        width: 100% !important;
    }
    div.stButton > button:hover {
        background-color: #4338ca !important;
        transform: translateY(-1px) !important;
        box-shadow: 0 4px 12px rgba(79, 70, 229, 0.3) !important;
    }
    
    /* Custom styling for streamlit elements */
    .stProgress > div > div > div > div {
        background-color: #4f46e5 !important;
    }
    
    /* Fix Invisible Text (System Dark Mode Override) */
    .stRadio p, .stRadio span, .stRadio label, .stMarkdownContainer p {
        color: #0f172a !important;
    }
</style>
"""
st.markdown(bento_slate_css, unsafe_allow_html=True)

# --- EMBEDDED HIGH-FIDELITY MOUNTAIN VIEW LOGO IN SVG ---
logo_svg = """
<svg width="240" height="240" viewBox="0 0 500 500" fill="none" xmlns="http://www.w3.org/2000/svg">
    <circle cx="250" cy="250" r="235" fill="#0f172a" stroke="#ffffff" stroke-width="4" />
    <circle cx="250" cy="250" r="225" fill="#0f172a" stroke="#ffffff" stroke-width="1" stroke-dasharray="5 5" />
    <defs>
        <path id="stTextPathTop" d="M 65,250 A 185,185 0 0,1 435,250" fill="none" />
        <path id="stTextPathBottom" d="M 435,250 A 185,185 0 0,1 65,250" fill="none" />
    </defs>
    <text fill="#ffffff" font-size="40" font-family="system-ui, sans-serif" font-weight="900" letter-spacing="0.1em" text-anchor="middle">
        <textPath href="#stTextPathTop" startOffset="50%">MOUNTAIN VIEW</textPath>
    </text>
    <text fill="#ffffff" font-size="18" font-family="system-ui, sans-serif" font-weight="500" letter-spacing="0.25em" text-anchor="middle">
        <textPath href="#stTextPathBottom" startOffset="50%">QUALITY • SERVICE • KNOWLEDGE</textPath>
    </text>
    <g transform="translate(0, 15)">
        <circle cx="250" cy="310" r="85" fill="none" stroke="#ffffff" stroke-width="4" />
        <circle cx="250" cy="310" r="70" fill="none" stroke="#ffffff" stroke-width="2" />
        <circle cx="250" cy="310" r="55" fill="none" stroke="#ffffff" stroke-width="2" stroke-dasharray="10 5" />
        <circle cx="250" cy="310" r="40" fill="none" stroke="#ffffff" stroke-width="1.5" />
        <circle cx="250" cy="310" r="25" fill="none" stroke="#ffffff" stroke-width="1" />
        <path d="M 250,310 L 250,395" stroke="#ffffff" stroke-width="3" />
        <path d="M 250,310 L 190,260" stroke="#ffffff" stroke-width="2" />
        <path d="M 250,310 L 320,280" stroke="#ffffff" stroke-width="2" />
        <path d="M 110,240 L 205,110 L 260,190" stroke="#ffffff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none" />
        <path d="M 200,200 L 295,90 L 390,240" stroke="#ffffff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none" />
        <path d="M 205,110 L 180,180 M 295,90 L 320,160" stroke="#ffffff" stroke-width="3" />
        <path d="M 120,240 L 155,160 M 380,240 L 345,160" stroke="#ffffff" stroke-width="8" stroke-linecap="round" fill="none" />
        <rect x="50" y="222" width="400" height="34" fill="#0f172a" stroke="#ffffff" stroke-width="4" rx="2" />
        <path d="M 60,256 L 65,264 L 70,256 L 75,264 L 80,256 L 85,264 L 90,256 L 95,264 L 100,256 L 105,264 L 110,256 L 115,264 L 120,256 L 125,264 L 130,256 L 135,264 L 140,256 L 145,264 L 150,256 L 155,264 L 160,256 L 165,264 L 170,256 L 175,264 L 180,256 L 185,264 L 190,256 L 195,264 L 200,256 L 205,264 L 210,256 L 215,264 L 220,256 L 225,264 L 230,256 L 235,264 L 240,256 L 245,264 L 250,256 L 255,264 L 260,256 L 265,264 L 270,256 L 275,264 L 280,256 L 285,264 L 290,256 L 295,264 L 300,256 L 305,264 L 310,256 L 315,264 L 320,256 L 325,264 L 330,256 L 335,264 L 340,256 L 345,264 L 350,256 L 355,264 L 360,256 L 365,264 L 370,256 L 375,264 L 380,256 L 385,264 L 390,256 L 395,264 L 400,256 L 405,264 L 410,256 L 415,264 L 420,256 L 425,264 L 430,256 L 435,264 L 440,256" stroke="#ffffff" stroke-width="4" fill="none" />
        <rect x="42" y="195" width="8" height="60" fill="#ffffff" rx="2" />
        <rect x="450" y="195" width="8" height="60" fill="#ffffff" rx="2" />
        <text x="250" y="247" fill="#ffffff" font-size="22" font-family="sans-serif" font-weight="900" letter-spacing="0.12em" text-anchor="middle">BUILDING MATERIALS</text>
    </g>
</svg>
"""


def render_svg_logo(svg_code):
    b64 = base64.b64encode(svg_code.encode("utf-8")).decode("utf-8")
    return f'<img src="data:image/svg+xml;base64,{b64}" style="max-width:100%; height:auto;" />'

def render_png_logo(file_path):
    with open(file_path, "rb") as f:
        data = f.read()
        b64 = base64.b64encode(data).decode("utf-8")
    return f'<img src="data:image/png;base64,{b64}" style="max-width:100%; height:auto;" />'


# --- INITIALIZE STATE ENGINE ---
if "enrolled" not in st.session_state:
    st.session_state.enrolled = False
if "driver_name" not in st.session_state:
    st.session_state.driver_name = ""
if "current_module" not in st.session_state:
    st.session_state.current_module = 0
if "current_slide" not in st.session_state:
    st.session_state.current_slide = 0
if "module_grades" not in st.session_state:
    st.session_state.module_grades = {}
if "module_completed" not in st.session_state:
    st.session_state.module_completed = {}
if "selected_answers" not in st.session_state:
    st.session_state.selected_answers = {}
if "quiz_submitted" not in st.session_state:
    st.session_state.quiz_submitted = {}
if "logs" not in st.session_state:
    st.session_state.logs = []


# --- TRAINING CONTENT DATABASE ---
MODULES_DATA = [
    {
        "id": "load_securement",
        "title": "Load Securement (NSC Standard 10)",
        "short": "Load Securement",
        "slides": [
            {
                "title": "Legal Compliance & Driver Liability",
                "subtitle": "AR 121/2009 and NSC Standard 10",
                "html": """
                <div class='accent-badge'>Liability Standard</div>
                <p>Under Alberta Regulation AR 121/2009 and NSC Standard 10, the truck driver holds <strong>100% of the legal liability</strong> for securing a load on any commercial vehicle weighing over <strong>4,500 kg</strong>.</p>
                <div class='info-callout'>
                    <strong>Mandated Checklist:</strong><br>
                    • Inspect all securement systems before leaving the yard.<br>
                    • Re-inspect cargo and adjust tension at regular legal intervals en-route.<br>
                    • Driving with a "major defect" in cargo securement is legally forbidden and carries heavy tickets and demerits.
                </div>
                """,
            },
            {
                "title": "The Zero-Movement Rule",
                "subtitle": "Containment and Stability",
                "html": """
                <div class='accent-badge'>Zero-Movement</div>
                <p>The law dictates that cargo must be fully contained, blocked, or immobilized so that it does not shift, slide, tilt, or fall.</p>
                <div class='info-callout'>
                    <strong>Zero-Movement standard means cargo MUST NOT:</strong><br>
                    • Shift to a point where vehicle stability is affected.<br>
                    • Leak, spill, blow off, or fall from the deck.<br>
                    • Slide forward, rearward, or laterally.
                </div>
                """,
            },
            {
                "title": "Securement Device Integrity",
                "subtitle": "Bungee Cord Restrictions",
                "html": """
                <div class='danger-badge'>Device Restraints</div>
                <p>All parts used to secure cargo must be in proper working order. They must have no knots, cracks, or frayed fibers.</p>
                <div class='bungee-card'>
                    <strong>⚠️ THE BUNGEE CORD RULE:</strong><br>
                    According to NSC Standard 10, bungee cords and tarp straps are <strong>strictly prohibited</strong> for use as primary tiedowns. They have no rated Working Load Limit (WLL) and may ONLY be used as supplementary restraints for lightweight tarps or edge protectors.
                </div>
                """,
            },
            {
                "title": "Working Load Limits (WLL)",
                "subtitle": "Hardware Verification",
                "html": """
                <div class='accent-badge'>Hardware Rules</div>
                <p>Every chain, strap, and hook must be marked with its Working Load Limit (WLL) tag.</p>
                <div class='bungee-card'>
                    <strong>❌ UNREADABLE TAGS = ZERO CAPACITY:</strong><br>
                    If a WLL tag is torn off, cut, or completely unreadable, its legal load capacity immediately downgrades to <strong>0 kg</strong>. You are strictly prohibited from using unmarked hardware.
                </div>
                """,
            },
            {
                "title": "The 50% Aggregate WLL Rule",
                "subtitle": "Core Mathematical Calculations",
                "html": """
                <div class='accent-badge'>Securement Math</div>
                <p>The total <strong>aggregate working load limit (WLL)</strong> of all tiedowns combined must equal at least <strong>50% of the weight</strong> of the cargo bundle being secured.</p>
                <div class='info-callout'>
                    <strong>Calculation Methods:</strong><br>
                    • <strong>Direct Tiedown (Anchor to Anchor):</strong> Full WLL of each strap is summed together.<br>
                    • <strong>Indirect Tiedown (Anchor to Cargo):</strong> WLL is calculated as 50% of the rating at the anchor end + 50% of the rating at the cargo end.
                </div>
                """,
            },
            {
                "title": "Minimum Tie-Down Quantities",
                "subtitle": "Length and Weight Thresholds",
                "html": """
                <div class='accent-badge'>Quantity Minimums</div>
                <p>When cargo is not blocked against forward movement, you must satisfy the minimum strap quantity rules based on physical length and weight:</p>
                <div class='info-callout'>
                    <strong>Unblocked Cargo Standards:</strong><br>
                    • <strong>1 Tiedown:</strong> Cargo is 1.52m (5ft) or shorter AND weighs 500 kg or less.<br>
                    • <strong>2 Tiedowns:</strong> Cargo is 1.52m or shorter and weighs over 500 kg OR is longer than 1.52m but under 3.04m regardless of weight.<br>
                    • <strong>3+ Tiedowns:</strong> Cargo exceeds 3.04m. Requires 2 tiedowns for the first 3.04m + 1 extra tiedown for each additional 3.04m or fraction thereof.
                </div>
                """,
            },
            {
                "title": "The Dual-Requirement Rule",
                "subtitle": "The Golden Rule of securement",
                "html": """
                <div class='success-badge'>The Golden Rule</div>
                <p>Strap counts must always satisfy BOTH the 50% Aggregate WLL rule AND the Minimum Tie-Down Quantity rule (based on length/weight).</p>
                <div class='bungee-card' style='border-left-color: #4f46e5 !important; background-color: #f5f3ff !important; border-color: #c7d2fe;'>
                    <strong>📊 THE DUAL-REQUIREMENT DECISION:</strong><br>
                    Always calculate both requirements independently. Whichever calculation yields the <strong>HIGHER</strong> number of straps is your legal minimum.
                </div>
                """,
            },
            {
                "title": "Belly Wrapping Prone Materials",
                "subtitle": "Neutralizing Rolling Forces",
                "html": """
                <div class='accent-badge'>Belly Wrapping</div>
                <p>For tubular loads prone to rolling (such as pipes, poles, or steel tubes), standard over-the-top strapping will fail because the inner pipes can slide laterally.</p>
                <div class='info-callout'>
                    <strong>Belly Wrapping mechanics:</strong><br>
                    • Loop the strap a full 360 degrees around the bundle before securing to the opposite trailer rail.<br>
                    • This creates active inward compression (anti-spreading force) that neutralizes lateral rolling forces.<br>
                    • It provides strong downward pressure directly into the core of the cargo.
                </div>
                """,
            },
            {
                "title": "Commodity-Specific: Dressed Lumber",
                "subtitle": "Division 2 Specific Requirements",
                "html": """
                <div class='accent-badge'>Dressed Lumber</div>
                <p>Dressed lumber and gypsum board are subject to specialized Division 2 rules:</p>
                <div class='info-callout'>
                    <strong>Multi-Tier Lumber Securement:</strong><br>
                    • Place lumber bundles side-by-side in direct contact.<br>
                    • For <strong>multiple tiers</strong>, you must block with side stakes or friction devices between tiers, and tie down over the top tier.<br>
                    • Specialized rules for metal coils or paper rolls trigger when the single or grouped weight reaches <strong>2,268 kg</strong>.
                </div>
                """,
            },
            {
                "title": "En-Route Inspection Schedule",
                "subtitle": "Mandatory Audit Stop Timelines",
                "html": """
                <div class='accent-badge'>En-Route Inspections</div>
                <p>Tension in straps changes as the trailer frame twists. Inspections are legally required at these strict intervals:</p>
                <div class='info-callout'>
                    <strong>Inspection Milestones:</strong><br>
                    • <strong>Pre-Trip:</strong> Completed before leaving the yard.<br>
                    • <strong>First Stop:</strong> Must check and log within the <strong>first 80 km</strong>.<br>
                    • <strong>En-Route Time:</strong> Every <strong>3 hours</strong> of driving.<br>
                    • <strong>En-Route Distance:</strong> Every <strong>240 km</strong>.<br>
                    • <strong>Duty Change:</strong> Upon any duty status change.
                </div>
                """,
            },
        ],
        "quiz": [
            {
                "id": "q1",
                "question": "Under AR 121/2009 and NSC Standard 10, who ultimately holds 100% of the liability for a load on a commercial vehicle over 4,500 kg?",
                "options": {
                    "a": "The Carrier",
                    "b": "The Dispatcher",
                    "c": "The Yard Loader",
                    "d": "The Driver",
                },
                "correct": "d",
                "explanation": "The driver holds complete liability once the vehicle moves onto a public roadway.",
            },
            {
                "id": "q2",
                "question": "What is the core consequence of the 'Zero-Movement Rule'?",
                "options": {
                    "a": "Cargo must be perfectly balanced over the axles.",
                    "b": "Cargo must not shift to the point that it affects vehicle stability, leak, spill, or blow off.",
                    "c": "Cargo must be secured entirely with chains rather than straps.",
                    "d": "Cargo must be inspected every hour to ensure zero movement.",
                },
                "correct": "b",
                "explanation": "Cargo must be contained or secured so it cannot leak, spill, blow off, fall, or shift in a way that impairs vehicle stability.",
            },
            {
                "id": "q3",
                "question": "According to NSC Standard 10, what is the approved use for bungee cords and tarp straps?",
                "options": {
                    "a": "Primary securement for lightweight cargo under 500kg.",
                    "b": "Direct tiedowns (anchor to anchor) if their WLL is marked.",
                    "c": "Supplementary restraint for lightweight equipment or tarps only.",
                    "d": "They are strictly prohibited on commercial vehicles.",
                },
                "correct": "c",
                "explanation": "They can only be used as supplementary restraint for lightweight equipment or tarps.",
            },
            {
                "id": "q4",
                "question": "If a tie-down strap has an unreadable, worn off, or cut WLL tag, what is its legal capacity?",
                "options": {
                    "a": "0 kg",
                    "b": "50% of its original rating.",
                    "c": "The lowest default rating for that strap width.",
                    "d": "It can be used if paired with a fully rated strap.",
                },
                "correct": "a",
                "explanation": "If the WLL tag is worn off, cut, or unreadable, its legal rating is exactly 0 kg.",
            },
            {
                "id": "q5",
                "question": "What is the 50% Aggregate WLL Rule?",
                "options": {
                    "a": "Strap WLLs must be downgraded by 50% if edge protection is missing.",
                    "b": "The total aggregate WLL of the securement system must be at least 50% of the cargo weight.",
                    "c": "Half of all tiedowns must be indirect tiedowns.",
                    "d": "A front end structure must withstand a load equal to 50% of the cargo weight, regardless of height.",
                },
                "correct": "b",
                "explanation": "The total aggregate WLL of the securement system must be at least 50% of the cargo weight.",
            },
            {
                "id": "q6",
                "question": "How is the aggregate WLL calculated for an indirect tiedown (anchor to cargo)?",
                "options": {
                    "a": "It is equal to 100% of the strap's WLL.",
                    "b": "It is equal to 50% of the WLL at the anchor end plus 50% of the WLL at the cargo end.",
                    "c": "It is half the value of a direct tiedown.",
                    "d": "It is the sum of all tiedowns divided by the number of anchor points.",
                },
                "correct": "b",
                "explanation": "Indirect tiedown calculations use 50% of the anchor end WLL plus 50% of the cargo end WLL.",
            },
            {
                "id": "q7",
                "question": "What is the minimum tiedown quantity required for cargo that is NOT blocked against forward movement, measures 2.0 meters long, and weighs 400 kg?",
                "options": {
                    "a": "1 tiedown",
                    "b": "2 tiedowns",
                    "c": "3 tiedowns",
                    "d": "4 tiedowns",
                },
                "correct": "b",
                "explanation": "For cargo between 1.52m and 3.04m, 2 tiedowns are legally required regardless of weight.",
            },
            {
                "id": "q8",
                "question": "When calculating securement requirements, if the Aggregate WLL rule dictates 2 straps but the Minimum Tie-Down Quantity rule (based on length) dictates 3 straps, how many straps are legally required?",
                "options": {
                    "a": "2 straps",
                    "b": "3 straps",
                    "c": "You can average the two rules (2.5 straps rounded up to 3).",
                    "d": "Whichever rule you prefer.",
                },
                "correct": "b",
                "explanation": "Whichever calculation yields the higher number of straps is the legal minimum.",
            },
            {
                "id": "q9",
                "question": "Why is 'Belly Wrapping' necessary for certain commodities like metal piping?",
                "options": {
                    "a": "It uses less strapping material.",
                    "b": "It is the only method approved for loads over 5,000 kg.",
                    "c": "It neutralizes rolling forces by creating active inward compression (anti-spreading force).",
                    "d": "It replaces the need for a front end structure (header board).",
                },
                "correct": "c",
                "explanation": "It loops around 360 degrees to create compression, neutralizing lateral rolling forces.",
            },
            {
                "id": "q10",
                "question": "Under Division 2 specific rules, how must multiple tiers of dressed lumber be secured?",
                "options": {
                    "a": "They only need to be tied down over the top tier.",
                    "b": "They must be blocked with side stakes or friction devices between tiers, then tied down over the top tier.",
                    "c": "Each individual tier must be tied down separately.",
                    "d": "Belly wrapping is mandatory for multiple tiers.",
                },
                "correct": "b",
                "explanation": "Tiers must be blocked with friction devices or stakes between them, and secured with straps over the top tier.",
            },
            {
                "id": "q11",
                "question": "For metal coils and paper rolls, specialized specific securement rules trigger when the single or grouped weight reaches what threshold?",
                "options": {
                    "a": "1,000 kg",
                    "b": "2,268 kg",
                    "c": "4,500 kg",
                    "d": "5,000 kg",
                },
                "correct": "b",
                "explanation": "Specialized rules trigger once the weight reaches 2,268 kg (5,000 lbs).",
            },
            {
                "id": "q12",
                "question": "What is the required schedule for en-route load inspections after the initial pre-trip inspection?",
                "options": {
                    "a": "Within the first 80 km, then every 3 hours of driving or 240 km (whichever occurs first), or upon a duty status change.",
                    "b": "Within the first 160 km, then every 4 hours of driving.",
                    "c": "Only at designated scale houses or inspection stations.",
                    "d": "Once every 24-hour shift cycle.",
                },
                "correct": "a",
                "explanation": "Inspections must be conducted within the first 80 km, then every 3 hours or 240 km, and at any duty status change.",
            },
        ],
    },
    {
        "id": "daily_inspections",
        "title": "Daily Inspections & Defect Reporting (Schedule 1)",
        "short": "Daily Inspections",
        "slides": [
            {
                "title": "The First Line of Defense",
                "subtitle": "The Trip Inspection Mandate",
                "html": """
                <div class='accent-badge'>Defect Prevention</div>
                <p>Daily trip inspections are an active safety check designed to find defects before they cause accidents, collisions, or road breakdowns.</p>
                <div class='info-callout'>
                    <strong>The Legal Mandate:</strong><br>
                    • It is a mandatory legal requirement for all commercial drivers to inspect, document, and report vehicle condition daily.<br>
                    • Early reporting protects your license, livelihood, and the motoring public.
                </div>
                """,
            },
            {
                "title": "The Operational Window",
                "subtitle": "Validity Limits",
                "html": """
                <div class='accent-badge'>Living Document</div>
                <p>A Trip Inspection Report governs your legal right to operate the vehicle for a strict, limited time window from the moment it is recorded.</p>
                <div class='bungee-card' style='border-left-color: #10b981 !important; background-color: #f0fdf4 !important; border-color: #a7f3d0;'>
                    <strong>⏰ THE 24-HOUR ACTIVE ZONE:</strong><br>
                    Your Trip Inspection Report is valid for exactly <strong>24 hours</strong> from when it is recorded. Operating a vehicle after 24 hours without completing a new inspection is illegal.
                </div>
                """,
            },
            {
                "title": "Mandatory Report Fields",
                "subtitle": "Avoiding Legal Invalidity",
                "html": """
                <div class='danger-badge'>Compliance Fields</div>
                <p>A Trip Inspection Report is legally <strong>invalid</strong> if any of these 8 fields are left blank:</p>
                <div class='info-callout'>
                    <strong>The 8 Mandatory Fields:</strong><br>
                    1. <strong>Vehicle ID:</strong> License plate or unit number.<br>
                    2. <strong>Mileage:</strong> Odometer or hubometer reading.<br>
                    3. <strong>Operator:</strong> Carrier name.<br>
                    4. <strong>Origin:</strong> Location where the inspection occurred.<br>
                    5. <strong>Status Log:</strong> Must state "Defects found" or "No defects".<br>
                    6. <strong>Timestamp:</strong> Date and time of the check.<br>
                    7. <strong>Sign-off:</strong> Driver's physical or digital signature.<br>
                    8. <strong>Inspector:</strong> Name of the person conducting the check.
                </div>
                """,
            },
            {
                "title": "Defect Categorization",
                "subtitle": "Minor vs. Major",
                "html": """
                <div class='accent-badge'>Defect Classes</div>
                <p>Vehicle defects are strictly classified into two categories, directing different immediate driver protocols:</p>
                <div class='info-callout'>
                    <strong>1. Minor Defect (Caution):</strong> Noticeable deterioration but safe to operate. Action: Record on current report immediately, notify carrier before the next trip inspection. You may drive safely.<br><br>
                    <strong>2. Major Defect (Stop):</strong> Imminent safety hazard. Action: <strong>The vehicle is immediately grounded.</strong> The driver SHALL NOT operate the vehicle and must report to the carrier without delay.
                </div>
                """,
            },
            {
                "title": "Schedule 1 Specifics: Air Brakes",
                "subtitle": "Brake System Defect Classifications",
                "html": """
                <div class='accent-badge'>Air Brake System</div>
                <p>Air brakes are the most safety-sensitive system. Classify faults as follows:</p>
                <div class='info-callout'>
                    • <strong>Minor Defects:</strong> Audible air leak; slow air pressure build-up in cabin reservoirs.<br>
                    • <strong>Major Defects:</strong> Pushrod stroke exceeds adjustment limit; air loss rate exceeds legal limit; low air warning system fails to function; inoperative service/parking brake.
                </div>
                """,
            },
            {
                "title": "Schedule 1 Specifics: Key Vehicles",
                "subtitle": "Fuel, Tires, Frame & Suspension",
                "html": """
                <div class='danger-badge'>Structural Warnings</div>
                <div class='info-callout'>
                    • <strong>Fuel System:</strong> Minor: Missing fuel tank cap. Major: Insecurely mounted fuel tank; dripping fuel leak.<br>
                    • <strong>Tires & Wheels:</strong> Major: Flat tire; exposed tire cords; loose/missing wheel fasteners; cracked rims.<br>
                    • <strong>Suspension:</strong> Major: Damaged/deflated airbags; cracked main spring leaf; loose U-bolts.<br>
                    • <strong>Frame & Body:</strong> Major: Visibly shifted, cracked, collapsing, or sagging frame members.
                </div>
                """,
            },
            {
                "title": "Mid-Shift Malfunctions (Section 15)",
                "subtitle": "Handling En-Route Defect Discoveries",
                "html": """
                <div class='accent-badge'>Section 15 Rules</div>
                <p>Inspections do not end when you leave the terminal yard. Under Section 15:</p>
                <div class='info-callout'>
                    <strong>En-Route Protocols:</strong><br>
                    • If a defect is identified mid-shift while en route, you must record it on your current active report immediately.<br>
                    • If it is a Major Defect, STOP the vehicle immediately, contact dispatch, and do not drive. If Minor, document it and continue safely.
                </div>
                """,
            },
            {
                "title": "Closing the Loop: Repair Certification",
                "subtitle": "Legal Requirements for Re-Operation",
                "html": """
                <div class='success-badge'>Safety Loop</div>
                <p>Once a major defect is logged, strict protocols must be met before operating again.</p>
                <div class='bungee-card'>
                    <strong>🛠️ THE REPAIR SIGN-OFF STANDARD:</strong><br>
                    The driver shall not operate the vehicle again until the report is explicitly amended to certify that the major defect has been repaired, corrected, or deemed unnecessary to repair by a certified technician. No signature, no driving.
                </div>
                """,
            },
        ],
        "quiz": [
            {
                "id": "q1",
                "question": "How long is a Trip Inspection Report legally valid from the time it is recorded?",
                "options": {
                    "a": "12 hours",
                    "b": "24 hours",
                    "c": "48 hours",
                    "d": "Until the end of the driver's shift",
                },
                "correct": "b",
                "explanation": "A Trip Inspection Report is valid for exactly 24 hours from the recorded time.",
            },
            {
                "id": "q2",
                "question": "Which of the following is NOT one of the 8 mandatory fields required for a Trip Inspection Report to be legally valid?",
                "options": {
                    "a": "Vehicle ID",
                    "b": "Fuel level",
                    "c": "Mileage (Odometer or hubometer reading)",
                    "d": "Status Log",
                },
                "correct": "b",
                "explanation": "Fuel level is not one of the 8 mandatory fields, though checking fuel is standard practice.",
            },
            {
                "id": "q3",
                "question": "What must the Status Log explicitly state on the Trip Inspection Report?",
                "options": {
                    "a": "The current weather conditions",
                    "b": "'Defects found' or 'No defects'",
                    "c": "The exact time of departure",
                    "d": "The next scheduled maintenance date",
                },
                "correct": "b",
                "explanation": "The Status Log must explicitly note either 'Defects found' or 'No defects'.",
            },
            {
                "id": "q4",
                "question": "What is the proper protocol when a Minor Defect is discovered before or during a shift?",
                "options": {
                    "a": "Stop the vehicle immediately and do not drive.",
                    "b": "Fix the defect yourself before continuing.",
                    "c": "The driver may continue the shift safely, but must report it in a timely manner (no later than the next required inspection).",
                    "d": "Ignore it until the next quarterly maintenance check.",
                },
                "correct": "c",
                "explanation": "The driver can continue their shift, but must document the minor defect and notify the carrier before the next inspection.",
            },
            {
                "id": "q5",
                "question": "What immediate actions must a driver take if a Major Defect is found?",
                "options": {
                    "a": "Drive carefully to the nearest repair facility.",
                    "b": "Note it on the report and inform the supervisor at the end of the shift.",
                    "c": "Attempt a temporary roadside repair to avoid delays.",
                    "d": "The vehicle is immediately grounded; the driver shall not drive and must report to the carrier without delay.",
                },
                "correct": "d",
                "explanation": "A major defect requires immediate grounding of the vehicle. The driver must not drive it.",
            },
            {
                "id": "q6",
                "question": "According to Schedule 1 specifics, how is an audible air leak classified?",
                "options": {
                    "a": "Major Defect",
                    "b": "Minor Defect",
                    "c": "Informational Warning",
                    "d": "Critical Failure",
                },
                "correct": "b",
                "explanation": "An audible air leak on its own is classified as a Minor Defect.",
            },
            {
                "id": "q7",
                "question": "How is a missing fuel tank cap classified?",
                "options": {
                    "a": "Major Defect",
                    "b": "Minor Defect",
                    "c": "Non-reportable issue",
                    "d": "Environmental Hazard",
                },
                "correct": "b",
                "explanation": "A missing fuel tank cap is classified as a Minor Defect under Schedule 1.",
            },
            {
                "id": "q8",
                "question": "Under Schedule 1, if the low air warning system fails, how is this defect categorized?",
                "options": {
                    "a": "Major Defect",
                    "b": "Minor Defect",
                    "c": "Secondary Defect",
                    "d": "Non-essential Defect",
                },
                "correct": "a",
                "explanation": "Failure of the low air warning system is categorized as a Major Defect.",
            },
            {
                "id": "q9",
                "question": "According to Section 15, what is the required procedure if a defect is identified mid-shift while en route?",
                "options": {
                    "a": "Wait until you return to the yard to record it.",
                    "b": "Record it on the current Trip Inspection Report immediately and action based on severity.",
                    "c": "Call dispatch only if it is a major defect; otherwise, do nothing.",
                    "d": "Create a separate 'En-Route' inspection document at the end of the day.",
                },
                "correct": "b",
                "explanation": "En-route defects must be recorded on the current report immediately and handled according to severity.",
            },
            {
                "id": "q10",
                "question": "After a Major Defect has been recorded, what specific step is required before the driver can legally operate the vehicle again?",
                "options": {
                    "a": "A verbal okay from the dispatcher over the radio.",
                    "b": "Waiting until the 24-hour report expires and starting a new one.",
                    "c": "The report must be explicitly amended to certify that the major defect has been repaired, corrected, or deemed unnecessary by a certified technician.",
                    "d": "A successful test drive around the yard by the driver.",
                },
                "correct": "c",
                "explanation": "The report must be explicitly amended and certified by a certified technician before operation can resume.",
            },
        ],
    },
    {
        "id": "hours_of_service",
        "title": "Hours of Service & 160km Exemption",
        "short": "Hours of Service",
        "slides": [
            {
                "title": "The Human Cost of Fatigue",
                "subtitle": "Cognitive and Motor Skill Deterioration",
                "html": """
                <div class='accent-badge'>Fatigue Science</div>
                <p>Hours of Service regulations exist to protect cognitive and motor skills. In Alberta, fatigue is a leading factor in highway incidents.</p>
                <div class='info-callout'>
                    <strong>Key Insights:</strong><br>
                    • Up to <strong>20% of fatal collisions</strong> involve driver fatigue.<br>
                    • Fatigue degrades <strong>motor skills</strong> (optimal vehicle control), <strong>response times</strong> (delayed hazard reaction), and <strong>cognitive decision-making</strong> (impaired judgment).
                </div>
                """,
            },
            {
                "title": "Who Operates Under Provincial Rules?",
                "subtitle": "Scope of the Alberta SFC",
                "html": """
                <div class='accent-badge'>Provincial Scope</div>
                <p>The framework applies strictly to carriers holding an Alberta Safety Fitness Certificate (SFC) who operate solely within Alberta:</p>
                <div class='info-callout'>
                    <strong>Provincial Rules Cover:</strong><br>
                    • Commercial vehicles with registered or actual weights of <strong>11,794 kg</strong> or greater.<br>
                    • Commercial passenger vehicles designed to seat <strong>11 or more</strong> passengers.<br>
                    • Operations that <strong>never cross</strong> provincial or international borders.
                </div>
                """,
            },
            {
                "title": "Categorizing Your Time",
                "subtitle": "The Duty Status Matrix",
                "html": """
                <div class='accent-badge'>Duty Matrix</div>
                <p>Every minute of your shift must be accurately classified into one of four states in the Duty Status Matrix:</p>
                <div class='info-callout'>
                    • <strong>Off-Duty:</strong> Completely relieved of all responsibility and not working.<br>
                    • <strong>Driving:</strong> Sitting in the driver's seat while the vehicle is in motion.<br>
                    • <strong>On-Duty (Not Driving):</strong> Inspecting, servicing, loading/unloading, waiting at scales, or completing paperwork.
                </div>
                """,
            },
            {
                "title": "The Absolute Limits of a Work Shift",
                "subtitle": "The 13/15/8 Timeline Limits",
                "html": """
                <div class='accent-badge'>Shift Capacity</div>
                <p>A work shift begins when you go On-Duty after required rest. Hitting either limit means no more driving until a full reset is completed:</p>
                <div class='info-callout'>
                    • <strong>13 HOURS:</strong> Maximum permitted driving time in a single shift.<br>
                    • <strong>15 HOURS:</strong> Maximum total On-Duty time (Hard Stop). No more driving permitted.<br>
                    • <strong>8 CONSECUTIVE HOURS:</strong> Uninterrupted Off-Duty reset required to start a new shift.
                </div>
                """,
            },
            {
                "title": "Pacing the Drive: Mandatory Breaks",
                "subtitle": "Driving Block Rules",
                "html": """
                <div class='accent-badge'>Driver Breaks</div>
                <p>Continuous driving is strictly regulated. You must break driving blocks with Off-Duty or On-Duty (Not Driving) time:</p>
                <div class='info-callout'>
                    • <strong>The 4-Hour Rule:</strong> Must take at least <strong>10 consecutive minutes</strong> of non-driving time.<br>
                    • <strong>The 6-Hour Rule:</strong> Must take at least <strong>30 consecutive minutes</strong> of non-driving time.
                </div>
                """,
            },
            {
                "title": "The Golden Rule of Local Driving",
                "subtitle": "The 160km Daily Exemption Criteria",
                "html": """
                <div class='success-badge'>Logbook Exemption</div>
                <p>You are legally exempt from filling out a daily grid logbook if you satisfy these three criteria:</p>
                <div class='info-callout'>
                    • <strong>1. The Boundary:</strong> You never operate beyond a <strong>160km radius</strong> from your home terminal.<br>
                    • <strong>2. The Return:</strong> You return to your home terminal and are released from work within <strong>15 hours</strong>.<br>
                    • <strong>3. The Record:</strong> Your carrier maintains accurate time records showing your exact start and end times for <strong>6 months</strong>.
                </div>
                """,
            },
            {
                "title": "Crossing the Boundary",
                "subtitle": "When the Exemption Breaks",
                "html": """
                <div class='danger-badge'>Exemption Loss</div>
                <p>What happens if your route diverts to 165km? Or a delay pushes your return to hour 16?</p>
                <div class='bungee-card'>
                    <strong>⚠️ IMMEDIATE EXEMPTION LOSS:</strong><br>
                    You immediately lose the local exemption. The paperwork requirement triggers instantly.<br>
                    • <strong>1. Start a Logbook:</strong> Retroactively record your entire day on a standard graph grid, starting from the moment you reported for duty.<br>
                    • <strong>2. The 7-Day Lookback:</strong> Record total On-Duty hours accumulated during the preceding 7 days.
                </div>
                """,
            },
            {
                "title": "Handling the Unexpected: Unplanned Events",
                "subtitle": "Adverse Driving and Emergencies",
                "html": """
                <div class='accent-badge'>Unexpected Events</div>
                <p>The law provides limited flexibility for events that could not be predicted before dispatch (known weather or rush-hour traffic does not count):</p>
                <div class='info-callout'>
                    • <strong>Adverse Driving Conditions (+2 Hours):</strong> Extend driving and on-duty limits by up to 2 hours if encountering unexpected snow, ice, fog, or hazards.<br>
                    • <strong>Emergencies:</strong> Exceed hours solely to reach the nearest place of safety.
                </div>
                """,
            },
        ],
        "quiz": [
            {
                "id": "q1",
                "question": "According to the guide, what percentage of fatal collisions involve driver fatigue?",
                "options": {
                    "a": "Up to 10%",
                    "b": "Up to 15%",
                    "c": "Up to 20%",
                    "d": "Up to 25%",
                },
                "correct": "c",
                "explanation": "Up to 20% of fatal collisions involve driver fatigue according to key research.",
            },
            {
                "id": "q2",
                "question": "What is the maximum permitted driving time in a single shift under Alberta provincial rules?",
                "options": {
                    "a": "11 hours",
                    "b": "13 hours",
                    "c": "14 hours",
                    "d": "15 hours",
                },
                "correct": "b",
                "explanation": "The maximum driving limit is 13 hours under Alberta provincial rules.",
            },
            {
                "id": "q3",
                "question": "How many consecutive hours of Off-Duty time are required to complete a mandatory reset and legally start a new shift?",
                "options": {
                    "a": "8 hours",
                    "b": "9 hours",
                    "c": "10 hours",
                    "d": "12 hours",
                },
                "correct": "a",
                "explanation": "Exactly 8 consecutive hours of off-duty time are required to complete a reset.",
            },
            {
                "id": "q4",
                "question": "Which of the following vehicles must operate under this provincial Hours of Service framework?",
                "options": {
                    "a": "A commercial vehicle with an actual weight of 10,000 kg.",
                    "b": "A passenger vehicle designed to seat 8 passengers.",
                    "c": "A commercial vehicle with a registered weight of 11,794 kg operating solely within Alberta.",
                    "d": "A commercial vehicle traveling from Alberta into British Columbia.",
                },
                "correct": "c",
                "explanation": "A commercial vehicle with a registered weight of 11,794 kg or more operating solely within Alberta operates under provincial rules.",
            },
            {
                "id": "q5",
                "question": "According to the '4-Hour Rule' for pacing the drive, a driver must take a break of at least:",
                "options": {
                    "a": "10 consecutive minutes of non-driving time.",
                    "b": "15 consecutive minutes of non-driving time.",
                    "c": "30 consecutive minutes of non-driving time.",
                    "d": "45 consecutive minutes of non-driving time.",
                },
                "correct": "a",
                "explanation": "The 4-Hour Rule requires a break of at least 10 consecutive minutes of non-driving time.",
            },
            {
                "id": "q6",
                "question": "What are the three criteria a driver must meet to be legally exempt from filling out a daily grid logbook?",
                "options": {
                    "a": "Stay within a 100km radius, return within 13 hours, and keep records for 3 months.",
                    "b": "Stay within a 160km radius, return within 15 hours, and the carrier maintains exact time records for 6 months.",
                    "c": "Stay within a 200km radius, return within 14 hours, and submit an electronic log.",
                    "d": "Operate only during daylight hours, return within 15 hours, and stay within city limits.",
                },
                "correct": "b",
                "explanation": "Exemption requires operating within 160km, returning within 15 hours, and carrier keeping records for 6 months.",
            },
            {
                "id": "q7",
                "question": "If your route diverts to 165km from the home terminal, what immediate action must be taken?",
                "options": {
                    "a": "Turn around immediately to get back under 160km.",
                    "b": "Call dispatch to request a one-day exemption extension.",
                    "c": "Immediately start a logbook retroactively for the day and complete a 7-day lookback.",
                    "d": "Nothing, as long as you still return to the terminal within 15 hours.",
                },
                "correct": "c",
                "explanation": "Exceeding 160km breaks the exemption. You must immediately start a logbook retroactively and do a 7-day lookback.",
            },
            {
                "id": "q8",
                "question": "Which of the following situations qualifies for the Adverse Driving Conditions exemption?",
                "options": {
                    "a": "Heavy rush hour traffic delays on your regular route.",
                    "b": "A snowstorm that was forecast and known at the time of dispatch.",
                    "c": "Waiting longer than expected at a customer location to unload.",
                    "d": "Encountering unexpected ice or physical highway hazards.",
                },
                "correct": "d",
                "explanation": "Only completely unexpected events like sudden physical hazards or unpredicted ice qualify.",
            },
            {
                "id": "q9",
                "question": "How long must a carrier retain the driver's exact start and end shift time records when operating under the logbook exemption?",
                "options": {
                    "a": "30 days",
                    "b": "3 months",
                    "c": "6 months",
                    "d": "1 year",
                },
                "correct": "c",
                "explanation": "Carrier must retain these exact time records for at least 6 months.",
            },
            {
                "id": "q10",
                "question": "Under the Duty Status Matrix, waiting at scales, loading/unloading, or completing paperwork is classified as:",
                "options": {
                    "a": "Off-Duty",
                    "b": "Driving",
                    "c": "On-Duty (Not Driving)",
                    "d": "Personal Conveyance",
                },
                "correct": "c",
                "explanation": "Wait at scales, load/unload, or completing paperwork is classified as On-Duty (Not Driving).",
            },
            {
                "id": "q11",
                "question": "Which impairment zone associated with fatigue is characterized by 'impaired judgment and situational awareness'?",
                "options": {
                    "a": "Motor Skills Zone",
                    "b": "Response Time Zone",
                    "c": "Cognitive Decision Making Zone",
                    "d": "Physical Fatigue Zone",
                },
                "correct": "c",
                "explanation": "The Cognitive Decision Making Zone is where impaired judgment and degraded situational awareness reside.",
            },
        ],
    },
]

# --- UI LOGIC ROUTER ---
if not st.session_state.enrolled:
    # --- ENROLLMENT SCREEN ---
    # 12-Column Bento Layout (Streamlit columns 8-4)
    left_pane, right_pane = st.columns([8, 4])

    with left_pane:
        st.markdown(
            """
            <div class='bento-card' style='border-top: 6px solid #4f46e5;'>
                <div class='display-header'>Driver Safety & Compliance Certification</div>
                <div class='section-subheader'>Mountain View Building Materials Training Portal</div>
                <p>Welcome to the official Mountain View Building Materials carrier training terminal. Complete three legal compliance modules and assessments to obtain your compliance credentials.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            """
            <div class='bento-card'>
                <div class='section-subheader' style='margin-bottom: 12px;'>Registration Module</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Streamlit Form inside Bento
        with st.form("enrollment_form"):
            driver_name = st.text_input(
                "Employee/Driver Name *",
                value=st.session_state.driver_name,
                placeholder="Enter full legal name",
            )

            submit_enroll = st.form_submit_button("Enroll and Begin Certification")
            if submit_enroll:
                if not driver_name.strip():
                    st.error("Please provide your legal name to enroll.")
                else:
                    st.session_state.driver_name = driver_name
                    st.session_state.enrolled = True
                    st.session_state.logs.append(
                        {
                            "time": datetime.datetime.now().strftime("%H:%M:%S"),
                            "event": "Driver Enrolled",
                        }
                    )
                    st.rerun()

        st.markdown(
            """
            <div class='bento-card'>
                <div class='section-subheader' style='margin-bottom: 12px;'>Curriculum Timeline</div>
                <div class='timeline-container'>
                    <div class='timeline-step active'>
                        <div class='timeline-indicator active'>1</div>
                        <div>
                            <strong style='color:#4f46e5;'>Module 1: Load Securement</strong><br>
                            <span style='font-size:12px; color:#64748b;'>NSC Standard 10 & AR 121/2009. Math & tie-down quantities.</span>
                        </div>
                    </div>
                    <div class='timeline-step'>
                        <div class='timeline-indicator incomplete'>2</div>
                        <div>
                            <strong>Module 2: Daily Inspections</strong><br>
                            <span style='font-size:12px; color:#64748b;'>Schedule 1, defect triage, Section 15, repair loops.</span>
                        </div>
                    </div>
                    <div class='timeline-step'>
                        <div class='timeline-indicator incomplete'>3</div>
                        <div>
                            <strong>Module 3: Hours of Service</strong><br>
                            <span style='font-size:12px; color:#64748b;'>Fatigue tracking, 13/15/8 rule, 160km exemption boundary.</span>
                        </div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with right_pane:
        # Mountain View Logo Card (Dark slate background)
        st.markdown(
            f"""
            <div class='bento-logo-card'>
                {render_png_logo("2026MVBM-LOGO_full white.png")}
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            """
            <div class='bento-card' style='margin-top:20px;'>
                <div class='section-subheader' style='margin-bottom: 12px;'>Certification Status</div>
                <div style='text-align: center; padding: 20px 0;'>
                    <span class='danger-badge' style='font-size:14px;'>Not Certified</span>
                    <h3 style='margin:10px 0 5px 0; font-weight:800; color:#0f172a;'>Progress: 0%</h3>
                    <p style='font-size:12px; color:#64748b; line-height:1.4;'>You must enroll and complete all modules with an 80% passing grade to receive your official compliance certificate.</p>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

else:
    # --- TRAINING DASHBOARD WORKSPACE (Double-Column [8, 4]) ---
    all_modules_completed = len(st.session_state.module_completed) == len(MODULES_DATA)

    if all_modules_completed:
        # --- SCREENSHOT OPTIMIZED CERTIFICATE PAGE ---
        st.markdown(
            """
            <div class='bento-card' style='text-align: center; padding: 15px; border-color: #10b981; background-color: #ecfdf5;'>
                <span class='success-badge' style='margin-bottom:0;'>🎉 Congratulations! Certification Complete</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("<br>", unsafe_allow_html=True)

      # Official certificate canvas (Responsive Mobile & Desktop)
        cert_html = f"""
        <style>
            /* Base Mobile-First Styles (Ultra-Compact) */
            .cert-container {{
                padding: 15px;
                border: 4px double #475569;
                border-radius: 12px;
                text-align: center;
                max-width: 100%;
                margin: 0 auto;
                background-color: #ffffff;
                box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            }}
            .cert-logo-box {{
                background-color: #0f172a;
                border-radius: 8px;
                padding: 10px;
                width: 120px;
                margin: 0 auto 10px auto;
                display: flex;
                justify-content: center;
                box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            }}
            .cert-main-title {{
                font-family: "Inter", sans-serif;
                font-size: 20px;
                font-weight: 900;
                color: #0f172a;
                text-transform: uppercase;
                margin-bottom: 2px;
            }}
            .cert-sub-title {{
                font-size: 10px;
                color: #64748b;
                text-transform: uppercase;
                letter-spacing: 0.1em;
                font-weight: 600;
                margin-bottom: 12px;
            }}
            .cert-recipient-text {{
                font-size: 12px;
                color: #475569;
                font-style: italic;
                margin: 0;
            }}
            .cert-recipient-name {{
                font-size: 20px;
                font-weight: 800;
                color: #4f46e5;
                border-bottom: 1px solid #e2e8f0;
                display: inline-block;
                padding-bottom: 2px;
                margin-bottom: 10px;
                min-width: 200px;
            }}
            .cert-desc {{
                max-width: 100%;
                margin: 0 auto 12px auto;
                font-size: 11px;
                color: #334155;
                line-height: 1.3;
            }}
            .cert-table-container {{
                margin: 0 auto 15px auto;
                max-width: 100%;
                border-top: 1px solid #e2e8f0;
                border-bottom: 1px solid #e2e8f0;
                padding: 5px 0;
            }}
            .cert-table {{
                width: 100%;
                border-collapse: collapse;
                font-size: 11px;
                text-align: left;
                color: #1e293b;
            }}
            .cert-footer-item {{
                font-size: 9px;
                color: #64748b;
                text-transform: uppercase;
                letter-spacing: 0.05em;
                display: block;
            }}
            .cert-footer-value {{
                font-size: 11px;
                font-weight: 600;
            }}
            .cert-key-value {{
                font-size: 10px;
                font-family: monospace;
                color: #4f46e5;
                font-weight: 600;
            }}

            /* Desktop Media Query Scaling (Kicks in automatically on wider screens) */
            @media (min-width: 768px) {{
                .cert-container {{
                    padding: 40px;
                    border-width: 10px;
                    border-radius: 20px;
                    max-width: 800px;
                }}
                .cert-logo-box {{
                    width: 220px;
                    padding: 20px;
                    margin-bottom: 20px;
                    border-radius: 16px;
                }}
                .cert-main-title {{
                    font-size: 36px;
                }}
                .cert-sub-title {{
                    font-size: 14px;
                    margin-bottom: 30px;
                }}
                .cert-recipient-text {{
                    font-size: 16px;
                }}
                .cert-recipient-name {{
                    font-size: 28px;
                    padding-bottom: 4px;
                    margin-bottom: 20px;
                    min-width: 300px;
                }}
                .cert-desc {{
                    font-size: 14px;
                    line-height: 1.6;
                    max-width: 600px;
                    margin-bottom: 30px;
                }}
                .cert-table-container {{
                    padding: 15px 0;
                    max-width: 500px;
                    margin-bottom: 30px;
                }}
                .cert-table {{
                    font-size: 13px;
                }}
                .cert-footer-item {{
                    font-size: 11px;
                }}
                .cert-footer-value {{
                    font-size: 13px;
                }}
                .cert-key-value {{
                    font-size: 12px;
                }}
            }}
        </style>

        <div class='cert-container' id='compliance-certificate'>
            
            <div class='cert-logo-box'>
                {render_png_logo("2026MVBM-LOGO_full white.png")}
            </div>
            
            <div class='cert-main-title'>Certificate of Compliance</div>
            <div class='cert-sub-title'>Official Safety Endorsement</div>
            
            <p class='cert-recipient-text'>This officially certifies that</p>
            <div class='cert-recipient-name'>{st.session_state.driver_name}</div>
            
            <p class='cert-desc'>
                Has successfully completed training and assessments on commercial load securement (NSC 10), pre-trip inspections (Schedule 1), and Hours of Service tracking.
            </p>
            
            <div class='cert-table-container'>
                <table class='cert-table'>
                    <tr style='border-bottom: 1px solid #f1f5f9;'>
                        <th style='padding: 6px; font-weight: 600;'>Module</th>
                        <th style='padding: 6px; font-weight: 600; text-align: right;'>Score</th>
                        <th style='padding: 6px; font-weight: 600; text-align: right;'>Status</th>
                    </tr>
                    <tr style='border-bottom: 1px solid #f1f5f9;'>
                        <td style='padding: 6px;'>Load Securement</td>
                        <td style='padding: 6px; text-align: right; font-family: monospace;'>{st.session_state.module_grades.get("load_securement", 0.0):.1f}%</td>
                        <td style='padding: 6px; text-align: right; color: #10b981; font-weight: 600;'>PASS</td>
                    </tr>
                    <tr style='border-bottom: 1px solid #f1f5f9;'>
                        <td style='padding: 6px;'>Daily Inspections</td>
                        <td style='padding: 6px; text-align: right; font-family: monospace;'>{st.session_state.module_grades.get("daily_inspections", 0.0):.1f}%</td>
                        <td style='padding: 6px; text-align: right; color: #10b981; font-weight: 600;'>PASS</td>
                    </tr>
                    <tr>
                        <td style='padding: 6px;'>Hours of Service</td>
                        <td style='padding: 6px; text-align: right; font-family: monospace;'>{st.session_state.module_grades.get("hours_of_service", 0.0):.1f}%</td>
                        <td style='padding: 6px; text-align: right; color: #10b981; font-weight: 600;'>PASS</td>
                    </tr>
                </table>
            </div>
            
            <div style='display: flex; justify-content: space-between; align-items: center; width: 100%; max-width: 600px; margin: 0 auto;'>
                <div style='text-align: left;'>
                    <span class='cert-footer-item'>Status</span>
                    <strong class='cert-footer-value' style='color: #10b981;'>CERTIFIED</strong>
                </div>
                <div style='text-align: center; padding: 0 5px;'>
                    <span class='cert-footer-item'>Key</span>
                    <strong class='cert-key-value'>MVBM-{st.session_state.driver_name[:4].upper() if st.session_state.driver_name else "DRIV"}-{datetime.date.today().strftime("%m%d")}</strong>
                </div>
                <div style='text-align: right;'>
                    <span class='cert-footer-item'>Date</span>
                    <strong class='cert-footer-value' style='color: #1e293b;'>{datetime.date.today().strftime("%b %d, %Y")}</strong>
                </div>
            </div>
        </div>
        """
        
        # Scrub leading spaces to prevent Markdown code block rendering
        clean_cert = "\n".join([line.strip() for line in cert_html.split("\n")])
        st.markdown(clean_cert, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Reset Session and Start Over"):
            st.session_state.enrolled = False
            st.session_state.module_completed = {}
            st.session_state.module_grades = {}
            st.session_state.quiz_submitted = {}
            st.session_state.selected_answers = {}
            st.session_state.current_module = 0
            st.session_state.current_slide = 0
            st.rerun()

    else:
        # Dashboard layout with Left and Right Columns
        main_col, side_col = st.columns([8, 4])

        current_module_index = st.session_state.current_module
        module_data = MODULES_DATA[current_module_index]
        module_id = module_data["id"]

        with main_col:
            # Active Module Bento Header
            st.markdown(
                f"""
                <div class='bento-card' style='border-top: 6px solid #4f46e5; margin-bottom: 20px;'>
                    <span class='accent-badge'>Active Module</span>
                    <h2 class='display-header'>{module_data["title"]}</h2>
                    <p style='color: #64748b; font-size:14px; margin-bottom:0;'>Progress through the study slides, then complete the quiz to proceed.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

            # Tab navigation for Slides vs Assessment
            active_tab = st.radio(
                "Select Workspace Action",
                ["📖 Learning Slides", "📝 Module Quiz"],
                horizontal=True,
                label_visibility="collapsed",
            )

            if "Slides" in active_tab:
                # --- SLIDES SUB-INTERFACES ---
                slides = module_data["slides"]
                current_slide_num = st.session_state.current_slide

                if current_slide_num >= len(slides):
                    st.session_state.current_slide = 0
                    current_slide_num = 0

                slide = slides[current_slide_num]
                
                clean_html = "\n".join([line.strip() for line in slide["html"].split("\n")])

                st.markdown(
                    f"""
                    <div class='bento-card' style='min-height: 400px;'>
                        <div style='display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; border-bottom: 1px solid #f1f5f9; padding-bottom: 10px;'>
                            <h3 style='font-weight:800; color:#0f172a; margin:0;'>{slide["title"]}</h3>
                            <span class='accent-badge' style='margin-bottom:0;'>Slide {current_slide_num + 1} of {len(slides)}</span>
                        </div>
                        <h4 style='font-size:16px; font-weight:600; color:#4f46e5; margin-bottom:15px;'>{slide["subtitle"]}</h4>
                        <div style='font-size:15px; line-height:1.6; color:#1e293b;'>
{clean_html}
</div>
</div>
                    """,
                    unsafe_allow_html=True,
                )

                # Navigation for Slides
                prev_col, space_col, next_col = st.columns([2, 6, 2])
                with prev_col:
                    if st.button("← Previous", disabled=(current_slide_num == 0)):
                        st.session_state.current_slide -= 1
                        st.rerun()
                with next_col:
                    if current_slide_num < len(slides) - 1:
                        if st.button("Next Slide →"):
                            st.session_state.current_slide += 1
                            st.rerun()
                    else:
                        st.markdown(
                            "<p style='font-size:12px; color:#059669; font-weight:600; text-align:right;'>💡 Slides Complete! Select 'Module Quiz' above.</p>",
                            unsafe_allow_html=True,
                        )

            else:
                # --- ASSESSMENT SUB-INTERFACE ---
                quiz_questions = module_data["quiz"]
                submitted = st.session_state.quiz_submitted.get(module_id, False)

                st.markdown(
                    """
                    <div class='bento-card'>
                        <div class='section-subheader' style='margin-bottom: 10px;'>Multiple-Choice Assessment</div>
                        <p style='font-size:13px; color:#64748b; margin-bottom:20px;'>A passing grade of <strong>80%</strong> is required to unlock the next compliance module. Answer all questions carefully.</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                # Render quiz questions inside Bento card
                user_answers = {}
                for idx, q in enumerate(quiz_questions):
                    q_id = f"{module_id}_{q['id']}"

                    # Retrieve previous choice if any
                    saved_choice = st.session_state.selected_answers.get(q_id, None)
                    options_list = list(q["options"].values())
                    options_keys = list(q["options"].keys())

                    default_idx = 0
                    if saved_choice in options_keys:
                        default_idx = options_keys.index(saved_choice)

                    st.markdown(
                        f"""
                        <div class='bento-card' style='background-color:#f8fafc; border-color:#e2e8f0; padding:18px; margin-bottom:15px;'>
                            <strong style='font-size:15px; color:#0f172a;'>Question {idx + 1}: {q["question"]}</strong>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

                    # Show Radio selection
                    choice_val = st.radio(
                        f"q_radio_{q_id}",
                        options_list,
                        index=default_idx,
                        key=f"widget_{q_id}",
                        disabled=submitted,
                        label_visibility="collapsed",
                    )

                    # Convert choice string back to option key ('a', 'b', 'c', 'd')
                    selected_key = options_keys[options_list.index(choice_val)]
                    st.session_state.selected_answers[q_id] = selected_key

                    # If submitted, show feedback immediately within the card layout
                    if submitted:
                        is_correct = selected_key == q["correct"]
                        if is_correct:
                            st.markdown(
                                f"""
                                <div style='background-color:#ecfdf5; border-left:4px solid #10b981; padding:10px 15px; border-radius:8px; font-size:13px; margin-top:10px;'>
                                    <strong style='color:#065f46;'>✓ Correct!</strong><br>
                                    <span style='color:#047857;'>{q["explanation"]}</span>
                                </div>
                                """,
                                unsafe_allow_html=True,
                            )
                        else:
                            correct_text = q["options"][q["correct"]]
                            st.markdown(
                                f"""
                                <div style='background-color:#fef2f2; border-left:4px solid #ef4444; padding:10px 15px; border-radius:8px; font-size:13px; margin-top:10px;'>
                                    <strong style='color:#991b1b;'>✗ Incorrect.</strong><br>
                                    <span style='color:#b91c1c;'>Correct Answer: <strong>({q["correct"].upper()}) {correct_text}</strong></span><br>
                                    <span style='color:#7f1d1d; font-size:12px;'>{q["explanation"]}</span>
                                </div>
                                """,
                                unsafe_allow_html=True,
                            )
                    st.markdown("<hr style='border: 1px solid #f1f5f9; margin: 15px 0;'>", unsafe_allow_html=True)

                # Submit & Grade Assessment Action
                if not submitted:
                    if st.button("Submit Assessment & Evaluate Grade"):
                        # Calculate grade percentage
                        correct_count = 0
                        for q in quiz_questions:
                            q_id = f"{module_id}_{q['id']}"
                            user_ans = st.session_state.selected_answers.get(q_id, None)
                            if user_ans == q["correct"]:
                                correct_count += 1

                        pct_grade = (correct_count / len(quiz_questions)) * 100.0
                        st.session_state.module_grades[module_id] = pct_grade
                        st.session_state.quiz_submitted[module_id] = True

                        is_passed = pct_grade >= 80.0
                        if is_passed:
                            st.session_state.module_completed[module_id] = True

                        # Log Event
                        status_str = "Passed" if is_passed else "Failed"
                        st.session_state.logs.append(
                            {
                                "time": datetime.datetime.now().strftime("%H:%M:%S"),
                                "event": f"Quiz {module_data['short']} {status_str}: {pct_grade:.1f}%",
                            }
                        )
                        st.rerun()
                else:
                    grade = st.session_state.module_grades.get(module_id, 0.0)
                    st.markdown(
                        f"""
                        <div class='bento-card' style='text-align: center; border-color: {"#10b981" if grade >= 80 else "#ef4444"}; background-color: {"#ecfdf5" if grade >= 80 else "#fef2f2"};'>
                            <h3 style='margin: 0; font-weight: 800; color: {"#065f46" if grade >= 80 else "#991b1b"};'>Your Score: {grade:.1f}%</h3>
                            <p style='font-size:14px; margin-top:5px; color: {"#047857" if grade >= 80 else "#b91c1c"};'>
                                {"✓ Congratulations! You passed this module." if grade >= 80 else "✗ You did not meet the 80% passing threshold."}
                            </p>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

                    if grade < 80.0:
                        if st.button("Retake Assessment"):
                            st.session_state.quiz_submitted[module_id] = False
                            # Clear selected answers for this module
                            for q in quiz_questions:
                                q_id = f"{module_id}_{q['id']}"
                                if q_id in st.session_state.selected_answers:
                                    del st.session_state.selected_answers[q_id]
                            st.rerun()

                    # Proceed Button (Only rendered or unlocked if passed)
                    if grade >= 80.0:
                        if current_module_index < len(MODULES_DATA) - 1:
                            if st.button("Unlock and Proceed to Next Module →"):
                                st.session_state.current_module += 1
                                st.session_state.current_slide = 0
                                st.rerun()
                        else:
                            if st.button("Complete Certification & Issue Certificate"):
                                st.rerun()

        with side_col:
            # Active driver badge
            st.markdown(
                f"""
                <div class='bento-card'>
                    <div class='section-subheader' style='margin-bottom: 12px;'>Driver Profile</div>
                    <div class='profile-badge'>
                        <div style='background-color:#4f46e5; color:white; width:42px; height:42px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-weight:700;'>
                            {st.session_state.driver_name[0].upper() if st.session_state.driver_name else "D"}
                        </div>
                        <div>
                            <strong style='font-size:15px; color:#0f172a; display:block;'>{st.session_state.driver_name}</strong>
                            <span style='font-size:11px; color:#64748b; font-family:monospace;'>Safety Portal</span>
                        </div>
                    </div>
                    <div style='font-size:12px; color:#475569; line-height:1.4; padding-top:4px;'>
                        <strong>Status:</strong> <span style='color:#4f46e5; font-weight:600;'>● Active Learning Mode</span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            # Program Progress Widget
            completed_modules_count = len(st.session_state.module_completed)
            total_modules_count = len(MODULES_DATA)
            overall_progress = (completed_modules_count / total_modules_count) * 100.0

            st.markdown(
                f"""
                <div class='bento-card'>
                    <div class='section-subheader' style='margin-bottom: 12px;'>Program Progress</div>
                    <div style='text-align: center; margin-bottom: 10px;'>
                        <strong style='font-size: 20px; color: #0f172a;'>{completed_modules_count} / {total_modules_count} Passed</strong>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.progress(completed_modules_count / total_modules_count)

            # Certification Log
            logs_html = ""
            for item in reversed(st.session_state.logs):
                logs_html += f"""
                <div style='display:flex; justify-content:space-between; font-size:11px; padding:6px 0; border-bottom:1px solid #f1f5f9; font-family:monospace;'>
                    <span style='color:#64748b;'>[{item['time']}]</span>
                    <strong style='color:#1e293b;'>{item['event']}</strong>
                </div>
                """

            st.markdown(
                f"""
                <div class='bento-card' style='max-height: 250px; overflow-y: auto;'>
                    <div class='section-subheader' style='margin-bottom: 12px;'>Live Activity Logs</div>
                    {logs_html if logs_html else "<div style='font-size:12px; color:#94a3b8;'>No activities logged yet.</div>"}
                </div>
                """,
                unsafe_allow_html=True,
            )

            st.markdown(
                f"""
                <div class='bento-logo-card' style='padding:20px;'>
                    {render_png_logo("2026MVBM-LOGO_full white.png")}
                </div>
                """,
                unsafe_allow_html=True,
            )
