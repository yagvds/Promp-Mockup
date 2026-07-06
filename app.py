import json

import streamlit as st
import streamlit.components.v1 as components


APP_TITLE = "Prompt Jersey Mockup"
APP_SUBTITLE = "Bikin prompt mockup jersey yang rapi, realistis, dan siap dipakai di image generator."

JERSEY_LOCK = (
    "Use the uploaded jersey design as the main reference. Apply the jersey design exactly the same as the provided "
    "design reference, without changing any detail. Preserve colors, pattern, motif, logo placement, sponsor placement, "
    "collar shape, sleeve details, side panels, stitching details, front design, back design, names, numbers, and all "
    "graphic elements."
)

NEGATIVE_PROMPT = (
    "Negative prompt: cartoon, anime, illustration, fake CGI, plastic fabric, unrealistic mockup, distorted jersey, "
    "warped logo, wrong colors, changed pattern, moved sponsor, incorrect number, incorrect name, unreadable text, "
    "bad stitching, messy collar, deformed fabric, blurry details, low resolution, watermark, signature, random text."
)


SPORTS = {
    "Sepak bola": "football / soccer jersey",
    "Futsal": "futsal jersey",
    "Basket": "basketball jersey",
    "Esport": "esports team jersey",
    "Voli": "volleyball jersey",
    "Running": "running jersey",
    "Badminton": "badminton jersey",
    "Padel": "padel jersey",
    "Custom": "custom sports jersey",
}

MOCKUP_TYPES = {
    "Dipakai model": "worn naturally by a real athlete or sportswear model",
    "Kursi stadion": "placed on an empty stadium seat as a realistic product mockup",
    "Locker room": "hanging or displayed inside a locker room",
    "Digantung": "hanging neatly on a hanger",
    "Flat lay": "laid flat neatly as a catalog product photo",
    "Dipegang tangan": "held open by hands facing the camera",
    "Detail close-up": "close-up product detail showing fabric, logo, collar, and stitching",
    "Studio katalog": "clean studio catalog product mockup",
}

VIEWS = {
    "Depan": "front view",
    "Belakang": "back view",
    "Depan & belakang": "front and back view presentation",
}

SLEEVES = {
    "Ikuti desain": "follow the uploaded jersey sleeve design",
    "Pendek": "short sleeve",
    "Panjang": "long sleeve",
    "Sleeveless": "sleeveless",
    "Raglan": "raglan sleeve construction",
}

FITS = {
    "Regular": "regular fit",
    "Slim": "slim athletic fit",
    "Oversized": "oversized streetwear fit",
    "Athletic": "performance athletic fit",
    "Ikuti desain": "follow the uploaded jersey fit",
}

CUTS = {
    "Pria": "men's cut",
    "Wanita": "women's cut",
    "Unisex": "unisex cut",
    "Kids": "kids/youth cut",
}

RATIOS = {
    "1:1": "square 1:1",
    "3:4": "portrait 3:4",
    "4:5": "Instagram portrait 4:5",
    "16:9": "landscape 16:9",
    "9:16": "vertical story 9:16",
}

ANGLES = {
    "Depan": "front-facing camera angle",
    "Belakang": "back-facing camera angle",
    "3/4": "three-quarter angle",
    "Close-up": "close-up product angle",
    "Top view": "top-down flat lay angle",
    "Low angle": "slightly low hero angle",
}

COLLARS = {
    "Ikuti desain": "follow the uploaded jersey collar shape",
    "V-Neck": "V-neck collar",
    "O-Neck": "round O-neck collar",
    "Polo": "polo collar",
    "Shanghai": "short stand collar",
    "Double V-Neck": "double V-neck collar",
    "Custom": "custom collar following the uploaded reference",
}

LIGHTING = {
    "Natural": "natural soft daylight",
    "Studio clean": "clean studio lighting",
    "Premium dark": "premium dark studio lighting",
    "Stadion": "realistic stadium lighting",
    "Indoor court": "bright indoor court lighting",
}

REFERENCE_FILES = {
    "Jersey utama": "main uploaded jersey design",
    "Logo team": "team logo reference",
    "Logo apparel": "apparel brand logo reference",
    "Sponsor": "sponsor logo/text reference",
    "Patch kiri": "left patch reference",
    "Patch kanan": "right patch reference",
}


def apply_style():
    st.markdown(
        """
        <style>
        .stApp {
            background: #f6f7f9;
            color: #16181d;
        }

        .stApp,
        .stApp p,
        .stApp span,
        .stApp label,
        .stApp li {
            color: #111827;
        }

        .block-container {
            max-width: 1160px;
            padding-top: 1.4rem;
            padding-bottom: 2rem;
        }

        .hero {
            background: #ffffff;
            border: 1px solid #e5e7eb;
            border-radius: 8px;
            padding: 24px 26px;
            margin-bottom: 16px;
        }

        .hero h1 {
            color: #111827;
            font-size: clamp(2rem, 4vw, 3.2rem);
            line-height: 1.05;
            margin: 0 0 8px 0;
            letter-spacing: 0;
        }

        .hero p {
            color: #4b5563;
            max-width: 760px;
            margin: 0;
            line-height: 1.55;
        }

        .section-title {
            color: #111827;
            font-weight: 800;
            font-size: 1.05rem;
            margin: 10px 0 4px;
        }

        div[data-testid="stVerticalBlockBorderWrapper"] {
            background: #ffffff;
            border: 1px solid #e5e7eb;
            box-shadow: none;
        }

        .stButton > button {
            border-radius: 8px;
            min-height: 42px;
            border: 1px solid #d1d5db;
            background: #ffffff;
            color: #111827;
            font-weight: 700;
        }

        .stButton > button:hover {
            border-color: #e11d48;
            color: #111827;
            background: #fff1f2;
        }

        .stButton > button[kind="primary"] {
            background: #e11d48;
            border-color: #e11d48;
            color: #ffffff;
        }

        .stButton > button[kind="primary"]:hover {
            background: #be123c;
            border-color: #be123c;
            color: #ffffff;
        }

        .stTextArea textarea {
            background: #ffffff;
            border-radius: 8px;
            border: 1px solid #d1d5db;
            color: #111827;
            font-size: 0.94rem;
            line-height: 1.55;
        }

        .stTextArea textarea::placeholder {
            color: #6b7280;
            opacity: 1;
        }

        div[data-baseweb="select"] > div,
        div[role="radiogroup"] label {
            background: #ffffff;
            color: #111827;
            border-radius: 8px;
        }

        div[data-baseweb="select"] span,
        div[data-baseweb="select"] input,
        div[role="radiogroup"] label span,
        div[role="radiogroup"] label p,
        label[data-testid="stWidgetLabel"] p {
            color: #111827;
        }

        div[data-baseweb="popover"],
        ul[role="listbox"],
        li[role="option"] {
            background: #ffffff;
            color: #111827;
        }

        li[role="option"]:hover {
            background: #fff1f2;
            color: #111827;
        }

        div[data-testid="stFileUploader"] {
            background: #fbfbfc;
            border: 1px dashed #cbd5e1;
            border-radius: 8px;
            padding: 10px;
        }

        div[data-testid="stFileUploader"] * {
            color: #111827;
        }

        div[data-testid="stFileUploader"] button {
            background: #ffffff;
            border: 1px solid #d1d5db;
            color: #111827;
            border-radius: 8px;
        }

        div[data-testid="stFileUploader"] button:hover {
            background: #fff1f2;
            border-color: #e11d48;
            color: #111827;
        }

        div[data-testid="stCaptionContainer"] {
            color: #6b7280;
        }

        div[data-testid="stCaptionContainer"] p,
        div[data-testid="stCaptionContainer"] span {
            color: #6b7280;
        }

        details,
        details p,
        details span {
            color: #111827;
        }

        .small-note {
            background: #fff7ed;
            border: 1px solid #fed7aa;
            border-radius: 8px;
            color: #7c2d12;
            padding: 11px 13px;
            margin: 8px 0 14px;
            line-height: 1.45;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def radio_choice(label, options, key, horizontal=True):
    return st.radio(label, list(options.keys()), key=key, horizontal=horizontal)


def upload_box(label, key):
    file = st.file_uploader(label, type=["png", "jpg", "jpeg", "webp"], key=key)
    if file:
        st.image(file, caption=label, use_column_width=True)
    return file


def count_uploaded_assets():
    upload_keys = ["main_jersey", "team_logo", "apparel_logo", "sponsor_logo", "left_patch", "right_patch"]
    return sum(1 for key in upload_keys if st.session_state.get(key) is not None)


def uploaded_asset_text():
    items = []
    key_map = {
        "main_jersey": "main uploaded jersey design",
        "team_logo": "team logo reference",
        "apparel_logo": "apparel logo reference",
        "sponsor_logo": "sponsor logo or sponsor text reference",
        "left_patch": "left patch reference",
        "right_patch": "right patch reference",
    }
    for key, label in key_map.items():
        if st.session_state.get(key) is not None:
            items.append(label)

    if not items:
        return "No asset uploaded inside this app yet. When using an image generator, upload the jersey design reference."

    return "Uploaded references available in this app: " + ", ".join(items) + "."


def build_prompt():
    sport = SPORTS[st.session_state.sport]
    mockup = MOCKUP_TYPES[st.session_state.mockup_type]
    view = VIEWS[st.session_state.view]
    sleeve = SLEEVES[st.session_state.sleeve]
    fit = FITS[st.session_state.fit]
    cut = CUTS[st.session_state.cut]
    ratio = RATIOS[st.session_state.ratio]
    angle = ANGLES[st.session_state.angle]
    collar = COLLARS[st.session_state.collar]
    lighting = LIGHTING[st.session_state.lighting]
    note = st.session_state.custom_note.strip()
    note_line = f"\nAdditional user note: {note}" if note else ""

    return f"""Professional realistic jersey mockup photoshoot.

Mockup style: {mockup}.
Sport category: {sport}.
View: {view}.
Image ratio: {ratio}.
Camera angle: {angle}.
Lighting: {lighting}.

Jersey construction:
Sleeve: {sleeve}.
Fit: {fit}.
Cut: {cut}.
Collar: {collar}.

Uploaded asset instruction:
{uploaded_asset_text()}
If team logo, apparel logo, sponsor, or patch references are uploaded, place them naturally according to the jersey layout and keep their shape, colors, proportions, and placement clean and readable.

Main jersey design instruction:
{JERSEY_LOCK}

Realism detail:
Create a photorealistic result that feels like a real product photoshoot, not a fake render. Make the jersey fabric detailed and believable: visible fabric weave, mesh texture, sublimation print, pattern continuity, motif detail, collar construction, sleeve trim, side panels, stitching, seams, folds, fabric thickness, shadows, natural wrinkles, logo print or embroidery, sponsor print, names, numbers, and all graphic elements.

Use clean composition, realistic depth, natural shadows, professional product presentation, sharp jersey details, and a ready-to-present mockup quality for client preview, apparel catalog, team launch, or social media promotion.{note_line}

{NEGATIVE_PROMPT}
"""


def generate_prompt():
    st.session_state.generated_prompt = build_prompt()


def render_copy_button(prompt):
    prompt_json = json.dumps(prompt)
    components.html(
        f"""
        <button id="copyPromptButton" type="button">Copy Hasil Prompt</button>
        <div id="copyStatus"></div>

        <script>
        const promptText = {prompt_json};
        const button = document.getElementById("copyPromptButton");
        const statusText = document.getElementById("copyStatus");

        async function copyPrompt() {{
            try {{
                await navigator.clipboard.writeText(promptText);
                statusText.textContent = "Prompt berhasil dicopy.";
            }} catch (error) {{
                const helper = document.createElement("textarea");
                helper.value = promptText;
                document.body.appendChild(helper);
                helper.select();
                document.execCommand("copy");
                document.body.removeChild(helper);
                statusText.textContent = "Prompt berhasil dicopy.";
            }}
        }}

        button.addEventListener("click", copyPrompt);
        </script>

        <style>
        body {{
            margin: 0;
            background: transparent;
            font-family: Inter, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        }}
        #copyPromptButton {{
            width: 100%;
            min-height: 44px;
            border: 1px solid #e11d48;
            border-radius: 8px;
            background: #e11d48;
            color: #ffffff;
            font-size: 14px;
            font-weight: 800;
            cursor: pointer;
        }}
        #copyPromptButton:hover {{
            background: #be123c;
            border-color: #be123c;
        }}
        #copyStatus {{
            min-height: 22px;
            padding-top: 8px;
            color: #166534;
            font-size: 13px;
        }}
        </style>
        """,
        height=82,
    )


def init_state():
    defaults = {
        "sport": "Sepak bola",
        "mockup_type": "Kursi stadion",
        "view": "Depan",
        "sleeve": "Ikuti desain",
        "fit": "Regular",
        "cut": "Unisex",
        "ratio": "3:4",
        "angle": "Depan",
        "collar": "Ikuti desain",
        "lighting": "Studio clean",
        "custom_note": "",
    }
    for key, value in defaults.items():
        st.session_state.setdefault(key, value)

    if "generated_prompt" not in st.session_state:
        st.session_state.generated_prompt = build_prompt()


st.set_page_config(page_title=APP_TITLE, page_icon="JM", layout="wide")
apply_style()
init_state()

st.markdown(
    f"""
    <div class="hero">
        <h1>{APP_TITLE}</h1>
        <p>{APP_SUBTITLE} Upload desain jersey, pilih style mockup, lalu copy prompt untuk dipakai di ChatGPT atau image generator.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

left, right = st.columns([0.96, 1.04], gap="large")

with left:
    with st.container(border=True):
        st.markdown('<div class="section-title">1. Upload Jersey & Asset</div>', unsafe_allow_html=True)
        st.caption("Upload opsional di sini untuk membantu menyusun prompt. Saat memakai image generator, upload juga file yang sama di sana.")

        upload_box("Upload Jersey Utama", "main_jersey")

        col_a, col_b = st.columns(2)
        with col_a:
            upload_box("Logo Team", "team_logo")
            upload_box("Sponsor", "sponsor_logo")
            upload_box("Patch Kiri", "left_patch")
        with col_b:
            upload_box("Logo Apparel", "apparel_logo")
            upload_box("Patch Kanan", "right_patch")

        st.markdown(
            f'<div class="small-note">{count_uploaded_assets()} file referensi terdeteksi. File ini membantu prompt, tetapi image generator tetap perlu menerima upload gambar aslinya.</div>',
            unsafe_allow_html=True,
        )

    with st.container(border=True):
        st.markdown('<div class="section-title">2. Pilih Mockup</div>', unsafe_allow_html=True)
        radio_choice("Jenis olahraga", SPORTS, "sport")
        radio_choice("Tampilan mockup", MOCKUP_TYPES, "mockup_type", horizontal=False)
        radio_choice("Tampak jersey", VIEWS, "view")
        radio_choice("Ukuran gambar", RATIOS, "ratio")

with right:
    with st.container(border=True):
        st.markdown('<div class="section-title">3. Setting Jersey</div>', unsafe_allow_html=True)
        col_1, col_2 = st.columns(2)
        with col_1:
            st.selectbox("Lengan", list(SLEEVES.keys()), key="sleeve")
            st.selectbox("Fitting", list(FITS.keys()), key="fit")
            st.selectbox("Gender / potongan", list(CUTS.keys()), key="cut")
        with col_2:
            st.selectbox("Angle", list(ANGLES.keys()), key="angle")
            st.selectbox("Kerah", list(COLLARS.keys()), key="collar")
            st.selectbox("Lighting", list(LIGHTING.keys()), key="lighting")

        st.text_area(
            "Catatan tambahan",
            key="custom_note",
            placeholder="Contoh: jersey di kursi stadion, detail logo terlihat jelas, background clean premium",
            height=90,
        )

        st.button("Generate Prompt", type="primary", use_container_width=True, on_click=generate_prompt)

    with st.container(border=True):
        st.markdown('<div class="section-title">Hasil Prompt</div>', unsafe_allow_html=True)
        st.caption("Copy prompt ini, lalu gunakan bersama gambar desain jersey di image generator.")
        st.text_area("Prompt siap pakai", value=st.session_state.generated_prompt, height=430)
        render_copy_button(st.session_state.generated_prompt)

        with st.expander("Lihat negative prompt"):
            st.write(NEGATIVE_PROMPT)

with st.sidebar:
    st.markdown("## Cara Pakai")
    st.write("1. Upload jersey utama.")
    st.write("2. Pilih olahraga dan tampilan mockup.")
    st.write("3. Atur lengan, fitting, kerah, angle, dan rasio.")
    st.write("4. Klik Generate Prompt.")
    st.write("5. Copy hasil prompt ke image generator.")
    st.markdown("## Cocok Untuk")
    st.write("Preview klien, katalog apparel, promosi tim, mockup sebelum produksi, dan konten launching jersey.")
